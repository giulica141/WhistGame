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

class GameScreen(Screen):
    def __init__(self):
        self.font = pygame.font.Font(None, 60)
        self.card_images = CardImages()
        self.hand_renderer = HandRenderer(self.card_images)
        self.table_cards_renderer = TableCardsRenderer(self.card_images)
        self.won_cards_renderer = WonCardsRenderer(self.card_images)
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
        self.test_played_cards = [None, Card(Suit.SPADES, Number.K),
                                  None, Card(Suit.SPADES, Number(7))]
        self.test_won_counts = [2, 1, 3, 2]
        
    def draw(self, screen):
        screen.fill(GREEN)

        # The human player
        self.hand_renderer.draw_fan(screen, self.test_hand, WIDTH // 2,
                                    HEIGHT - CARD_HEIGHT - HAND_BOTTOM_MARGIN)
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
        self.won_cards_renderer.draw(screen, self.test_won_counts[0], WIDTH // 2 - 300, HEIGHT - 140, orientation = 0)
        self.won_cards_renderer.draw(screen, self.test_won_counts[1], CARD_HEIGHT + HAND_SIDE_MARGIN, 90, orientation = -90)
        self.won_cards_renderer.draw(screen, self.test_won_counts[2], WIDTH // 2 + 300, 140, orientation = 180)
        self.won_cards_renderer.draw(screen, self.test_won_counts[3], WIDTH - CARD_HEIGHT - HAND_SIDE_MARGIN - 25, HEIGHT - 113, orientation = 90)
        self.back_button.draw(screen)

    def handle_event(self, event):
        if self.back_button.is_clicked(event):
            return "Back"
        return None