import pygame

from .button import Button
from .utils import draw_centered_text
from .settings import GOLD, BLACK, BIDDING_PANEL_COLOR
from .settings import BIDDING_PANEL_WIDTH, BIDDING_PANEL_HEIGHT
from .settings import BIDDING_PANEL_RADIUS, BIDDING_BUTTON_COLOR
from .settings import BIDDING_BUTTON_HOVER_COLOR
from .settings import BIDDING_BUTTON_WIDTH, BIDDING_BUTTON_HEIGHT
from .settings import BIDDING_BUTTON_SPACING, BIDDING_TITLE_FONT_SIZE
from .settings import BIDDING_BUTTON_FONT_SIZE

# This class will display the available bidding options
class BiddingPanel:
    def __init__(self, center_x, center_y):
        self.rect = pygame.Rect(0, 0, BIDDING_PANEL_WIDTH, BIDDING_PANEL_HEIGHT)
        self.rect.center = (center_x, center_y)
        self.font = pygame.font.Font(None, BIDDING_TITLE_FONT_SIZE)
        self.buttons = []

    # This function will create and center the available bidding buttons
    def set_options(self, cards_count, forbidden_bid = None):
        self.buttons.clear()
        # This includes the zero as a valid bidding option
        count = cards_count + 1
        # This calculates the total width occupied by the buttons
        total_width = (count * BIDDING_BUTTON_WIDTH + (count - 1) * BIDDING_BUTTON_SPACING)
        # The center of the entire group of buttons
        start_x = self.rect.centerx - total_width // 2
        y = self.rect.bottom - BIDDING_BUTTON_HEIGHT - 14
        
        for i in range(count):
            x = start_x + i * (BIDDING_BUTTON_WIDTH + BIDDING_BUTTON_SPACING)
            button = Button(x, y, BIDDING_BUTTON_WIDTH, BIDDING_BUTTON_HEIGHT, str(i),
                            BIDDING_BUTTON_COLOR, BIDDING_BUTTON_HOVER_COLOR, BLACK,
                            font_size = BIDDING_BUTTON_FONT_SIZE, enabled = (i != forbidden_bid))
            self.buttons.append(button)

    # This will draw the panel and the bidding buttons
    def draw(self, screen):
        pygame.draw.rect(screen, BIDDING_PANEL_COLOR, self.rect,
                         border_radius = BIDDING_PANEL_RADIUS)
        pygame.draw.rect(screen, GOLD, self.rect, width = 2, border_radius = BIDDING_PANEL_RADIUS)
        draw_centered_text(screen, "Place your bid", self.font, GOLD, self.rect.centerx,
                           self.rect.top + 23)
        
        for button in self.buttons:
            button.draw(screen)

    # If the button was clicked, the function will return the selected bid
    def handle_event(self, event):
        for button in self.buttons:
            if button.is_clicked(event):
                return int(button.text)
        return None