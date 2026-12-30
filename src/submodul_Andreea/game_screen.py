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

class GameScreen(Screen):
    def __init__(self):
        self.font = pygame.font.Font(None, 60)
        self.card_images = CardImages()
        self.hand_renderer = HandRenderer(self.card_images)
        self.back_button = Button(WIDTH - 220, HEIGHT - 80, 200, 60,
                                  "Back", GOLD, LIGHT_GOLD, BLACK)
        self.test_hand = [Card(Suit.HEARTS, Number(7)), Card(Suit.CLUBS, Number(8)),
                          Card(Suit.DIAMONDS, Number(9)), Card(Suit.SPADES, Number(10)),
                          Card(Suit.HEARTS, Number.J), Card(Suit.CLUBS, Number.Q),
                          Card(Suit.HEARTS, Number.K), Card(Suit.DIAMONDS, Number.A)]
        self.test_bot_hand = [None] * 8
        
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
        self.back_button.draw(screen)

    def handle_event(self, event):
        if self.back_button.is_clicked(event):
            return "Back"
        return None