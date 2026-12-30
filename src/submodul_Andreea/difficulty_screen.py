import pygame

from .screen import Screen
from .button import Button
from .settings import WIDTH, HEIGHT, GREEN, GOLD, LIGHT_GOLD, BLACK, WHITE

# This is the screen that will be responsible with the selection of the difficulty
# level of the bots 
# It initializes the difficulty options and the defult selection, which is medium
class DifficultyScreen(Screen):
    def __init__(self):
        self.font = pygame.font.Font(None, 80)
        self.small_font = pygame.font.Font(None, 40)
        # This is the set to medium as the default difficulty
        self.selected_difficulty = "Medium"
        self.buttons = []
        names = ["Easy", "Medium", "Difficulty"]
        
        # This is the sequence that will create a button for each difficulty level
        for i in range(len(names)):
            button = Button((WIDTH - 300) // 2, 280 + i * 100, 300,
                            70, names[i], GOLD, LIGHT_GOLD, BLACK)
            self.buttons.append(button)
        
        self.back_button = Button(WIDTH - 220, HEIGHT - 80, 200, 60,
                                  "Back", GOLD, LIGHT_GOLD, BLACK)

    # This is the function that renders the difficulty options and highlights the selected one 
    def draw(self, screen):
        screen.fill(GREEN)
        title = self.font.render("SELECT DIFFICULTY", True, WHITE)
        title_rect = title.get_rect(center = (WIDTH // 2, 120))
        screen.blit(title, title_rect)
        # This is the display of the current selected difficulty
        selected = self.small_font.render("Selected: " + self.selected_difficulty,
                                          True, GOLD)
        selected_rect = selected.get_rect(center = (WIDTH // 2, 200))
        screen.blit(selected, selected_rect)

        for button in self.buttons:
            button.draw(screen)

            # This highlights the selected option of the difficulty with a white outline
            if button.text == self.selected_difficulty:
                pygame.draw.rect(screen, WHITE, button.rect, width = 3,
                                 border_radius = 10)
        
        self.back_button.draw(screen)

    # This will update the difficulty selected by the player or returns to the menu
    def handle_event(self, event):
        for button in self.buttons:
            if button.is_clicked(event):
                self.selected_difficulty = button.text
                return None

        if self.back_button.is_clicked(event):
            return "Back"

        return None
    
    # This is the getter of the current selected difficulty level
    def get_difficulty(self):
        return self.selected_difficulty