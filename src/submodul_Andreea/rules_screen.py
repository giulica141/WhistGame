import pygame

from .screen import Screen
from .button import Button
from .utils import draw_centered_text, draw_text
from .settings import WIDTH, HEIGHT, GREEN, GOLD, LIGHT_GOLD, BLACK, WHITE

# This is the class that holds the screen displaying the basic rules of the game
# It will initialize the fontsand the rule sections
class RulesScreen(Screen):
    def __init__(self):
        self.title_font = pygame.font.Font(None, 80)
        self.heading_font = pygame.font.Font(None, 40)
        self.text_font = pygame.font.Font(None, 32)
        # Each of the sections will contain a heading and a description
        self.sections = [("1. Objective",
                         "rule 1"),
                         ("2. Bidding", 
                         "rule 2"),
                         ("3. Playing",
                         "rule 3"), 
                         ("4. Scoring",
                         "rule 4")
                        ]
        self.back_button = Button(WIDTH - 220, HEIGHT - 80, 200, 60, "Back",
                                  GOLD, LIGHT_GOLD, BLACK)
    
    # This is the function that will render the rules inside the panel
    # that will hold the information
    def draw(self, screen):
        screen.fill(GREEN)
        draw_centered_text(screen, "HOW TO PLAY", self.title_font, WHITE,
                           WIDTH // 2, 90)
        # This draws the panel background and the gold border
        panel = pygame.Rect(70, 150, WIDTH - 140, 530)
        pygame.draw.rect(screen, (16, 69, 42), panel, border_radius = 15)
        pygame.draw.rect(screen, GOLD, panel, width = 2, border_radius = 15)

        # This sequence displays each rule section 
        for i in range(len(self.sections)):
            heading, description = self.sections[i]
            y = 180 + i * 120
            draw_text(screen, heading, self.heading_font, GOLD, 110, y)
            draw_text(screen, description, self.text_font, WHITE, 110, y + 45)
            self.back_button.draw(screen)

    # This function returns to the main menu when the "Back" button is clicked 
    def handle_event(self, event):
        if self.back_button.is_clicked(event):
            return "Back"
        return None