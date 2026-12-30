import pygame

from .settings import BIDDING_DISABLED_COLOR, BIDDING_DISABLED_TEXT_COLOR

# This is the class for the interactive buttons on the screen
# They are interactive buttons with hover and click detection
# It initializes the button's geometry and its visual propeerties
class Button:
    def __init__(self, x, y, width, height, text, color,
                 hover_color, text_color, font_size = 36, enabled = True):
        # The rectangle defines the drawing area and the clickable area
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.font = pygame.font.Font(None, font_size)
        self.enabled = enabled

    # This renders the button and the centered text
    def draw(self, screen):
        mouse_position = pygame.mouse.get_pos()

        # The disabled buttons do not react to mouse movement
        if not self.enabled:
            color = BIDDING_DISABLED_COLOR
            text_color = BIDDING_DISABLED_TEXT_COLOR
        elif self.rect.collidepoint(mouse_position):
            color = self.hover_color
            text_color = self.text_color
        else:
            color = self.color
            text_color = self.text_color

        pygame.draw.rect(screen, color, self.rect, border_radius = 10)

        # This centers the text inside the button 
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center = self.rect.center)
        screen.blit(text_surface, text_rect)

    # This function will return True if the button was clicked with the left button of the mouse
    def is_clicked(self, event):
        return (self.enabled and event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
                and self.rect.collidepoint(event.pos))