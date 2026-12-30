from abc import ABC, abstractmethod

# This is an abstract class that defines the common interface that will be used
# fro all of the screens in the game
class Screen(ABC):
    # This is the function that will render the screen and its graphical components
    @abstractmethod
    def draw(self, screen):
        pass
    
    # And this function processes the inout and returns an action
    @abstractmethod
    def handle_event(self, event):
        pass