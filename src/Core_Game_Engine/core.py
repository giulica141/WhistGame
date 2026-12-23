from enum import IntEnum, Enum
import random

class Number(IntEnum):
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    J = 12
    Q = 13
    K = 14
    A = 15


class Suit(Enum):
    HEARTS = 0
    SPADES = 1
    DIAMONDS = 2
    CLUBS = 3


class Player:
    # Constructor
    def __init__(self, name: str):
        self.name = name
        self.hand = Hand()
        self.score = 0
        self.current_bid = -1 # the game has not started yet
        self.tricks_won = 0

    def bid(self, number: int):
        # Validate argument
        if number < 0:
            raise TypeError("The bid must be greater than 0.")
        
        self.current_bid = number


class Card:
    # Constructor
    def __init__(self, suit: Suit, number: Number):
        # Validate arguments
        if not isinstance(suit, Suit) or not isinstance(number, Number):
            raise TypeError("Arguments must be of type Suit and Number")

        self.suit = suit
        self.number = number


class Deck:
    # Constructor
    def __init__(self):
        self.cards = []
        for s in Suit:
            for n in Number:
                self.cards.append(Card(s, n))

    def shuffle(self):
        random.shuffle(self.cards)

    # Deals the cards to the players and returns the trump or None
    def deal(self, players: list[Player], cards_count: int) -> Card | None:
        # Shuffle the deck
        self.shuffle()

        deck_copy = self.cards.copy()
        
        for p in players:
            p.hand.clear()
            for i in range(cards_count):
                p.hand.append(deck_copy.pop())

        if cards_count == 8:
            return None

        trump = deck_copy.pop()
        return trump

class Hand:
    # Constructor
    def __init__(self, cards: list[Card] | None = None):
        if cards is None:
            self.active_cards = []
        else:
            self.active_cards = cards

    def append(self, card: Card):
        self.active_cards.append(card)

    def remove(self, card: Card):
        self.active_cards.remove(card)

    def clear(self):
        self.active_cards.clear()

    def get_valid_cards(self, led_suit: Suit | None, trump_suit: Suit | None) -> list[Card]:
        # Rules: suit, trump, other
        suit_cards = []
        trump_cards = []

        # First player can start the game with any card
        if led_suit is None:
            return self.active_cards.copy()

        for c in self.active_cards:
            if c.suit == led_suit:
                suit_cards.append(c)
            elif c.suit == trump_suit:
                trump_cards.append(c)

        if suit_cards:
            return suit_cards

        if trump_cards:
            return trump_cards

        return self.active_cards.copy()