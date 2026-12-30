import pygame

from .screen import Screen
from .button import Button
from .settings import WIDTH, HEIGHT
from .settings import GREEN, GOLD, LIGHT_GOLD, BLACK, WHITE
from .card_images import CardImages
from ..Core_Game_Engine.core import Card, Number, Suit
from .hand_renderer import HandRenderer
from .settings import CARD_HEIGHT, HAND_BOTTOM_MARGIN
from .settings import HAND_CARD_SPACING, HAND_CURVATURE
from .settings import HAND_TOP_MARGIN, HAND_SIDE_MARGIN
from .table_cards_renderer import TableCardsRenderer
from .won_cards_renderer import WonCardsRenderer
from .bidding_panel import BiddingPanel
from .settings import TABLE_CARDS_SCALE, TRUMP_BORDER_PADDING
from .settings import BIDDING_PANEL_HEIGHT, BIDDING_PANEL_MARGIN

class GameScreen(Screen):
    def __init__(self):
        self.font = pygame.font.Font(None, 60)
        self.card_images = CardImages()
        self.hand_renderer = HandRenderer(self.card_images)
        self.table_cards_renderer = TableCardsRenderer(self.card_images)
        self.won_cards_renderer = WonCardsRenderer(self.card_images)
        self.hovered_card_index = None
        self.back_button = Button(WIDTH - 140, HEIGHT - 60, 120, 40,
                                  "Back", GOLD, LIGHT_GOLD, BLACK)
        self.test_hand = [Card(Suit.HEARTS, Number(7)), Card(Suit.CLUBS, Number(8)),
                          Card(Suit.DIAMONDS, Number(9)), Card(Suit.SPADES, Number(10)),
                          Card(Suit.HEARTS, Number.J), Card(Suit.CLUBS, Number.Q),
                          Card(Suit.HEARTS, Number.K), Card(Suit.DIAMONDS, Number.A)]
        self.test_bot_hand = [None] * 8
        # Temporary
        # I used these values for testing the GUI 
        self.test_trump = None
        self.test_played_cards = [None, None, None, None]
        self.test_won_counts = [0, 0, 0, 0]
        # Temporary bidding state
        self.is_bidding = True
        self.test_bids = [None, None, None, None]

        # Calculating the positions of the bidding panel below the trump acrd
        panel_y = (HEIGHT // 2 + int(CARD_HEIGHT * TABLE_CARDS_SCALE) // 2 +
                   TRUMP_BORDER_PADDING + BIDDING_PANEL_MARGIN + BIDDING_PANEL_HEIGHT // 2)
        self.bidding_panel = BiddingPanel(WIDTH // 2, panel_y)
        # Simulating a forbidden bidding value
        self.bidding_panel.set_options(len(self.test_hand), 3) 
        
    def draw(self, screen):
        screen.fill(GREEN)

        # This detects the card currently located under the cursor
        if not self.is_bidding and self.test_played_cards[0] is None:
            self.hovered_card_index = self.hand_renderer.get_hovered_card(pygame.mouse.get_pos())
        else:
            self.hovered_card_index = None

        # The human player
        self.hand_renderer.draw_fan(screen, self.test_hand, WIDTH // 2,
                                    HEIGHT - CARD_HEIGHT - HAND_BOTTOM_MARGIN, hovered_index = self.hovered_card_index)
        # The bot on the left
        self.hand_renderer.draw_fan(screen, self.test_bot_hand, CARD_HEIGHT + HAND_SIDE_MARGIN,
                                    HEIGHT // 2, orientation = -90, hidden = True)
        # The bot at the top
        self.hand_renderer.draw_fan(screen, self.test_bot_hand, WIDTH // 2,
                                    CARD_HEIGHT + HAND_TOP_MARGIN, orientation = 180, hidden = True)
        # The bot on the right
        self.hand_renderer.draw_fan(screen, self.test_bot_hand, WIDTH - CARD_HEIGHT - HAND_SIDE_MARGIN,
                                    HEIGHT // 2, orientation = 90, hidden = True)
        self.table_cards_renderer.draw(screen, self.test_trump, self.test_played_cards, WIDTH //2, HEIGHT // 2)
        self.won_cards_renderer.draw(screen, self.test_won_counts[0], WIDTH // 2 - 300, HEIGHT - 140, orientation = 0, bid = self.test_bids[0])
        self.won_cards_renderer.draw(screen, self.test_won_counts[1], CARD_HEIGHT + HAND_SIDE_MARGIN, 90, orientation = -90, bid = self.test_bids[1])
        self.won_cards_renderer.draw(screen, self.test_won_counts[2], WIDTH // 2 + 300, 140, orientation = 180, bid = self.test_bids[2])
        self.won_cards_renderer.draw(screen, self.test_won_counts[3], WIDTH - CARD_HEIGHT - HAND_SIDE_MARGIN - 25, HEIGHT - 113, orientation = 90, bid = self.test_bids[3])
        # Display the bidding panel only during the bidding phase
        if self.is_bidding:
            self.bidding_panel.draw(screen)
        self.back_button.draw(screen)

    # This function will move the selected card from the hand to the table
    def play_card(self, index):
        # This will prevent the playre from playing more cards
        if self.test_played_cards[0] is not None:
            return
        # This will remove the selected card from the player's hand
        card = self.test_hand.pop(index)
        # Placing the card on the table
        self.test_played_cards[0] = card
        # Resetting the mouse interaction
        self.hovered_card_index = None
        self.hand_renderer.card_areas.clear() 

    #This function will handle the mouse interaction with the game screen
    def handle_event(self, event):
        if self.back_button.is_clicked(event):
            return "Back"
        # This will handle the bidding interaction 
        if self.is_bidding:
            bid = self.bidding_panel.handle_event(event)
            if bid is not None:
                self.place_bid(bid)
            return None
        # This will detect a left mouse button click
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            # Identifying the card located under the cursor
            index = self.hand_renderer.get_hovered_card(event.pos)
            if index is not None:
                self.play_card(index)
        return None

    # This will store the selected bid and finish the bidding phase
    def place_bid(self, bid):
        self.test_bids[0] = bid
        self.is_bidding = False