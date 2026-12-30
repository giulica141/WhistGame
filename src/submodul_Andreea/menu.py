import pygame

from .screen import Screen
from .button import Button
from .settings import WIDTH, GREEN, GOLD, LIGHT_GOLD, BLACK, WHITE

# This is the main menu of the game
# This initializes the title font and the menu buttons 
class Menu(Screen):
    def __init__(self):
        self.font = pygame.font.Font(None, 100)

        self.buttons = []

        names = ["Play", "Difficulty", "Rules", "Exit"]

        # This generates the vertically aligned buttons 
        for i in range(len(names)):
            button = Button((WIDTH - 300) // 2, 280 + i * 100, 300,
                            70, names[i], GOLD, LIGHT_GOLD, BLACK)
            self.buttons.append(button)

    # This renders the main menu buttons and the title 
    def draw(self, screen):
        screen.fill(GREEN)
        # This is the position of the title at the center of the window
        title = self.font.render("WHIST", True, WHITE)
        title_rect = title.get_rect(center = (WIDTH // 2, 150))
        screen.blit(title, title_rect)

        for button in self.buttons:
            button.draw(screen)

    # This function will return the action associated with the clecked menu button
    def handle_event(self, event):
        for button in self.buttons:
            if button.is_clicked(event):
                return button.text
        # If the button was clicked, no action is returned
        return None