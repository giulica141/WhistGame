import pygame

from .settings import HAND_FAN_ANGLE, HAND_CARD_SPACING, HAND_CURVATURE
from .settings import HAND_HOVER_OFFSET

class HandRenderer:
    def __init__(self, card_images):
        self.card_images = card_images
        # This will store the positions and masks of the cards
        self.card_areas = []

    def draw_fan(self, screen, cards, center_x, center_y,
                 orientation = 0, hidden = False, hovered_index = None):
        # This treats only the cards of the human player
        if not hidden:
            self.card_areas = []
        count = len(cards)
        if count == 0:
            return
        middle = (count - 1) / 2
        
        for i in range(count):
            offset = i - middle
            angle = offset * HAND_FAN_ANGLE
            x = offset* HAND_CARD_SPACING
            y = offset ** 2 * HAND_CURVATURE
            position = pygame.Vector2(x, y)
            position = position.rotate(-orientation)

            if hidden:
                image = self.card_images.get_back()
            else:
                image = self.card_images.get_image(cards[i])

            rotated_image = pygame.transform.rotozoom(image, orientation - angle, 1)
            rect = rotated_image.get_rect(center = (center_x + position.x, center_y + position.y))
            if not hidden:
                # This creates a mask from the visible pixels of the card
                mask = pygame.mask.from_surface(rotated_image)
                # Here, the original area is stored for a stable hover detection
                self.card_areas.append((i, rect.copy(), mask))
                # This raises the card currently under the mouse cursor
                if i == hovered_index:
                    rect.y -= HAND_HOVER_OFFSET
            screen.blit(rotated_image, rect)
    # This function will return the index of the card located under the mouse cursor
    def get_hovered_card(self, mouse_position):
        # This sequence checks the cards
        for index, rect, mask in reversed(self.card_areas):
            if rect.collidepoint(mouse_position):
                # Converting the coordinates to image coordinates
                local_x = mouse_position[0] - rect.x
                local_y = mouse_position[1] - rect.y 
                # This checks ehether the pixel belongs to the visible part of the card
                if mask.get_at((local_x, local_y)):
                    return index
        return None