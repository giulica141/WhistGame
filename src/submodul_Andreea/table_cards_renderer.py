import pygame

from .settings import GOLD, WHITE, CARD_RADIUS, TABLE_CARDS_SCALE
from .settings import PLAYED_CARD_HORIZONTAL, PLAYED_CARD_VERTICAL
from .settings import TRUMP_BORDER_WIDTH, TRUMP_BORDER_PADDING
from .settings import CARD_WIDTH, CARD_HEIGHT
from .utils import draw_centered_text

# This calss renders the trump card and the played cards on the table
class TableCardsRenderer:
    def __init__(self, card_images):
        self.card_images = card_images
        self.font = pygame.font.Font(None, 26)

    # This function will return a smaller card image for the central table area 
    def get_scaled_image(self, card):
        image = self.card_images.get_image(card)
        width = int(image.get_width() * TABLE_CARDS_SCALE)
        height = int(image.get_height() * TABLE_CARDS_SCALE)
        return pygame.transform.smoothscale(image, (width, height))

    # This function will draw the trump card with its border
    # If there is no trump card, there will be drawn only a gold frame
    def draw_trump(self, screen, card, center_x, center_y):
        width = int(CARD_WIDTH * TABLE_CARDS_SCALE)
        height = int(CARD_HEIGHT * TABLE_CARDS_SCALE)
        # This defines the trump card area
        rect = pygame.Rect(0, 0, width, height)
        rect.center = (center_x, center_y)
        # Here, the border is drawn regardless of the existence of a trump card
        border_rect = rect.inflate(2 * TRUMP_BORDER_PADDING, 2 * TRUMP_BORDER_PADDING)
        pygame.draw.rect(screen, GOLD, border_rect, width = TRUMP_BORDER_WIDTH,
                         border_radius = CARD_RADIUS)
        # This will display a message if the trump does not exist that round
        if card is None:
            draw_centered_text(screen, "No", self.font, WHITE, center_x, center_y - 10)
            draw_centered_text(screen, "Trump", self.font, WHITE, center_x, center_y + 10)
            return
        image = self.get_scaled_image(card)
        screen.blit(image, rect)

        # Here is created the larger rectangle that will be situated around the trump card
        border_rect = rect.inflate(2 * TRUMP_BORDER_PADDING, 2* TRUMP_BORDER_PADDING)
        pygame.draw.rect(screen, GOLD, border_rect, width = TRUMP_BORDER_WIDTH,
                         border_radius = CARD_RADIUS)
        screen.blit(image, rect)

    # This function will draw each played cared in front of its player
    def draw_played_cards(self, screen, cards, center_x, center_y):
        # The positions of the cards are the same with its player
        positions = [(center_x, center_y + PLAYED_CARD_VERTICAL),
                     (center_x - PLAYED_CARD_HORIZONTAL, center_y),
                     (center_x, center_y - PLAYED_CARD_VERTICAL),
                     (center_x + PLAYED_CARD_HORIZONTAL, center_y)]
        
        for i in range(len(positions)):
            # If the player has not played a card yet, the player will be skipped
            # This is necessary so that the layers play their card in order, not all at once
            if cards[i] is None:
                continue
            
            image = self.get_scaled_image(cards[i])
            rect = image.get_rect(center = positions[i])
            screen.blit(image, rect)

    # This function will render the cards on the table 
    def draw(self, screen, trump, cards, center_x, center_y):
        self.draw_trump(screen, trump, center_x, center_y)
        self.draw_played_cards(screen, cards, center_x, center_y)