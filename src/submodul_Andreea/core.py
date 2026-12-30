import pygame

from .menu import Menu
from .game_screen import GameScreen
from .settings import WIDTH, HEIGHT, FPS
from .difficulty_screen import DifficultyScreen
from .rules_screen import RulesScreen

class Interface:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Whist")
        self.difficulty_screen = DifficultyScreen()
        self.rules_screen = RulesScreen()

        self.clock = pygame.time.Clock()
        self.running = True
        self.menu = Menu()
        self.game_screen = GameScreen()
        self.current_screen = self.menu

    def handle_action(self, action):
        if action == "Exit":
            self.running = False
        elif action == "Play":
            print(self.difficulty_screen.get_difficulty())
            self.current_screen = self.game_screen
        elif action == "Back":
            self.current_screen = self.menu
        elif action == "Difficulty":
            self.current_screen = self.difficulty_screen
        elif action == "Rules":
            self.current_screen = self.rules_screen

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    action = self.current_screen.handle_event(event)
                    self.handle_action(action)

            self.current_screen.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()

if __name__ == "__main__":
    interface = Interface()
    interface.run()