import pygame

from .settings import GOLD, WHITE, CARD_RADIUS
from .settings import WON_CARD_SCALE, WON_CARD_OFFSET
from .settings import WON_MAX_VISIBLE_CARDS, WON_LABEL_MARGIN
from .utils import draw_centered_text

# This calss renders the collected cards and will hold the number of hands won
class WonCardsRenderer:
    def __init__(self, card_images):
        # Here, the cards will be prepared for the player orientation
        self.font = pygame.font.Font(None, 26)
        # Resizing the back of the cards
        image = card_images.get_back()
        width = int(image.get_width() * WON_CARD_SCALE)
        height = int(image.get_height() * WON_CARD_SCALE)
        self.back_image = pygame.transform.smoothscale(image, (width, height))
        # Start rotating the images before using them
        self.rotated_images = {}
        
        for orientation in [0, -90, 180, 90]:
            self.rotated_images[orientation] = pygame.transform.rotate(self.back_image, orientation)
        
    # This function will draw a collected card stack that will be oriented towards its owner
    def draw(self, screen, won_count, center_x, center_y, orientation = 0, bid = None):
        # Here, the selection of the image corresponding to the player's orientation takes place
        image = self.rotated_images[orientation]
        rect = image.get_rect(center = (center_x, center_y))
        # The area occupied by the stack of cards
        stack_rect = rect.copy()

        if won_count == 0:
            # Display an empty frame if there are no hands won
            pygame.draw.rect(screen, GOLD, rect, width = 2, border_radius = CARD_RADIUS)
        else:
            # Each of the won hands will contain 4 cards so that the screen does not get too busy
            visible_cards = min(won_count * 4, WON_MAX_VISIBLE_CARDS)
        
            for i in range(visible_cards):
                # This calculates the placement of the card
                position = pygame.Vector2(i * WON_CARD_OFFSET, -i * WON_CARD_OFFSET)
                # Rotate the cards according to the seat of each player
                position = position.rotate(-orientation)
                card_rect = rect.move(round(position.x), round(position.y))
                screen.blit(image, card_rect)
                # Expanding the bounding to include a new card
                stack_rect = stack_rect.union(card_rect)
        
        if bid is None:
            bid_text = "-"
        else:
            bid_text = str(bid)
        # This will display the number of hands won and the bid
        label = "Won: " + str(won_count) + " Bid: " + bid_text
        # This keeps the counter of won hands horizontal
        draw_centered_text(screen, label, self.font, WHITE, stack_rect.centerx,
                           stack_rect.bottom + WON_LABEL_MARGIN)