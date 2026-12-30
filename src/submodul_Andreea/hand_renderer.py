import pygame

from .settings import HAND_FAN_ANGLE, HAND_CARD_SPACING, HAND_CURVATURE

class HandRenderer:
    def __init__(self, card_images):
        self.card_images = card_images

    def draw_fan(self, screen, cards, center_x, center_y,
                 orientation = 0, hidden = False):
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
            screen.blit(rotated_image, rect)