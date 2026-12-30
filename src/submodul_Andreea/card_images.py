import pygame

from pathlib import Path 

from .settings import CARD_HEIGHT, CARD_WIDTH, CARD_RADIUS, CARD_SIDE_CROP
from ..Core_Game_Engine.core import Number, Suit

# This class loads, processes and stores the cards
class CardImages:
    def __init__(self):
        # This resolves the assets directory independently of the working directory
        self.directory = Path(__file__).resolve().parent / "assets" / "cards"
        # Here, the images are stored to avoid loading them again and again 
        self.images = {}
        numbers = ["7", "8", "9", "10", "j", "q", "k", "a"]
        suits = ["clubs", "diamonds", "hearts", "spades"]
        # Here is a map of the suits and the card number 
        self.number_names = {Number(7): "7", Number(8): "8", Number(9): "9",
                             Number(10): "10", Number.J: "j", Number.Q: "q",
                             Number.K: "k", Number.A: "a"}
        self.suit_names = {Suit.CLUBS : "clubs", Suit.DIAMONDS: "diamonds",
                           Suit.HEARTS: "hearts", Suit.SPADES: "spades"}

        # The loading of the file names of the cards takes place here
        for number in numbers:
            for suit in suits:
                name = number + "_" + suit
                self.images[name] = self.load_image(name)
        
        # And here is the loading of the back image used for all of the cards
        self.back = self.load_image("back")

    # This function loads, crops, resizes and rounds the corners of the cards
    def load_image(self, name):
        path = self.directory / name
        # This will allow the control of the opacity
        image = pygame.image.load(str(path)).convert_alpha()
        # This will handle the resizing of the cards  
        image = pygame.transform.smoothscale(image, (CARD_WIDTH + 2 * CARD_SIDE_CROP,
                                             CARD_HEIGHT))
        # This removes the rectangular margins of the card 
        crop_rect = pygame.Rect(CARD_SIDE_CROP, 0, CARD_WIDTH, CARD_HEIGHT)
        image = image.subsurface(crop_rect).copy()
        return self.round_corners(image)

    # This function returns the image associated with with a Card object 
    def get_image(self, card):
        # Here, the card's rank and suit are converted into the filename
        number = self.number_names[card.number]
        suit = self.suit_names[card.suit]
        name = number + "_" + suit
        return self.images[name]

    # This is the getter of the back of the cards
    def get_back(self):
        return self.back

    # This function applies a transparency mask to create a rounded corner 
    def round_corners(self, image):
        # This creates the mask with the same dimensions as the image
        mask = pygame.Surface(image.get_size(), pygame.SRCALPHA)
        # This defines the visible area
        pygame.draw.rect(mask, (255, 255, 255, 255), mask.get_rect(),
                         border_radius = CARD_RADIUS)
        # Here, the image is multiplied by the mask to make the outer edge of the card transparent
        image.blit(mask, (0, 0), special_flags = pygame.BLEND_RGBA_MULT)
        return image