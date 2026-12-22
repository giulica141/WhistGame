# Bots for the whist game (4 players, 32 cards).
from __future__ import annotations

import random
from abc import ABC, abstractmethod
from dataclasses import dataclass, field, replace

from Core_Game_Engine.core import Card, Deck, Number, Player, Suit

PLAYERS_COUNT = 4
DECK_SIZE = 32
LOWEST_NUMBER = Number.SEVEN

# MediumBot bidding, tuned by letting the bots play against each other
HIGHER_WEIGHT = 0.7
# Chance that a side suit ace wins when it leads the first trick, by cards per player.
# Small rounds are risky: opponents often lack the suit and have to trump. Measured by simulation.
SIDE_ACE_CHANCE = {1: 0.44, 2: 0.31, 3: 0.32, 4: 0.38, 5: 0.47, 6: 0.57, 7: 0.67, 8: 1.0}

# DifficultBot dealing
UNDEALT = "undealt"   # place for the cards nobody received
DEAL_ATTEMPTS = 50


# What anyone sitting at the table can see. Does NOT contain the opponents' cards.
@dataclass
class GameState:
    cards_per_player: int                 # cards dealt to each player this round
    trump_suit: Suit | None               # None = round without trump
    players: list[str]                    # names in seating order; the first one bids and leads first
    trump_card: Card | None = None        # the card turned up to set the trump, if any
    bids: dict[str, int] = field(default_factory=dict)        # name -> bid
    tricks_won: dict[str, int] = field(default_factory=dict)  # name -> tricks won
    current_trick: list[tuple[str, Card]] = field(default_factory=list)
    finished_tricks: list[list[tuple[str, Card]]] = field(default_factory=list)

    # The suit to follow, or None if the bot leads the trick
    @property
    def led_suit(self) -> Suit | None:
        return self.current_trick[0][1].suit if self.current_trick else None


# True if `card`, played after `other`, beats it
def beats(card: Card, other: Card, trump_suit: Suit | None) -> bool:
    if card.suit == other.suit:
        return card.number > other.number
    return card.suit == trump_suit


# The (name, card) pair currently winning the trick on the table
def winning_play(trick: list[tuple[str, Card]], trump_suit: Suit | None) -> tuple[str, Card]:
    best = trick[0]
    for play in trick[1:]:
        if beats(play[1], best[1], trump_suit):
            best = play
    return best


# Points for one round: 5 + bid if the bid is met exactly, otherwise minus the difference.
# Must match the scoring used by the engine.
def round_score(bid: int, tricks: int) -> int:
    return 5 + bid if tricks == bid else -abs(bid - tricks)


# Common base class. A bot only decides; the engine applies the decision.
class Bot(Player, ABC):
    def valid_bids(self, state: GameState) -> list[int]:
        bids = list(range(state.cards_per_player + 1))
        # The last bidder cannot make the bids add up to the number of cards
        if len(state.bids) == PLAYERS_COUNT - 1:
            forbidden = state.cards_per_player - sum(state.bids.values())
            if forbidden in bids:
                bids.remove(forbidden)
        return bids

    def valid_cards(self, state: GameState) -> list[Card]:
        return self.hand.get_valid_cards(state.led_suit, state.trump_suit)

    # How many more tricks the bot needs to reach its bid
    def tricks_needed(self, state: GameState) -> int:
        return state.bids[self.name] - state.tricks_won.get(self.name, 0)

    @abstractmethod
    def choose_bid(self, state: GameState) -> int: ...

    @abstractmethod
    def choose_card(self, state: GameState) -> Card: ...


# Easy level: any legal move, picked at random
class EasyBot(Bot):
    def choose_bid(self, state: GameState) -> int:
        return random.choice(self.valid_bids(state))

    def choose_card(self, state: GameState) -> Card:
        return random.choice(self.valid_cards(state))


# Medium level: fixed rules, looks only at its own hand and at the table
class MediumBot(Bot):
    # Adds up the winning chance of every card, then takes the closest allowed bid
    def choose_bid(self, state: GameState) -> int:
        expected = sum(self.win_chance(card, state) for card in self.hand.active_cards)
        return min(self.valid_bids(state), key=lambda bid: abs(bid - expected))

    # Rough chance (0..1) that a card wins a trick, judged before the round starts
    def win_chance(self, card: Card, state: GameState) -> float:
        my_cards = self.hand.active_cards
        unseen = DECK_SIZE - len(my_cards)
        # Chance that a given unseen card is in an opponent's hand and not left in the deck
        in_play = (PLAYERS_COUNT - 1) * len(my_cards) / unseen

        mine_higher = sum(c.suit == card.suit and c.number > card.number for c in my_cards)
        higher = sum(n > card.number for n in Number) - mine_higher
        chance = (1 - in_play * HIGHER_WEIGHT) ** higher

        # A side suit card can also be trumped
        if state.trump_suit is not None and card.suit != state.trump_suit:
            chance *= SIDE_ACE_CHANCE[state.cards_per_player]
        return chance

    def choose_card(self, state: GameState) -> Card:
        def strength(card: Card) -> tuple[bool, int]:
            return card.suit == state.trump_suit, card.number

        cards = self.valid_cards(state)
        wants_trick = self.tricks_needed(state) > 0

        # Leading: strongest card to win, weakest card to stay out of trouble
        if not state.current_trick:
            return max(cards, key=strength) if wants_trick else min(cards, key=strength)

        _, best = winning_play(state.current_trick, state.trump_suit)
        winners = [c for c in cards if beats(c, best, state.trump_suit)]
        losers = [c for c in cards if not beats(c, best, state.trump_suit)]
        plays_last = len(state.current_trick) == PLAYERS_COUNT - 1

        if wants_trick:
            if not winners:
                return min(losers, key=strength)
            # Nobody can answer the last card, so the cheapest winner is enough
            return min(winners, key=strength) if plays_last else max(winners, key=strength)

        # Avoiding tricks: get rid of the most dangerous card that still loses
        if losers:
            return max(losers, key=strength)
        # Forced to beat the table: play low and hope someone goes higher
        return max(winners, key=strength) if plays_last else min(winners, key=strength)


# Difficult level: Monte Carlo. Imagines many deals that fit what it has seen,
# plays each one to the end with MediumBots and keeps the option with the best average score.
class DifficultBot(Bot):
    def __init__(self, name: str, simulations: int = 40):
        super().__init__(name)
        self.simulations = simulations

    def choose_bid(self, state: GameState) -> int:
        totals = dict.fromkeys(self.valid_bids(state), 0)
        for _ in range(self.simulations):
            hands = self.guess_hands(state)
            for bid in totals:
                totals[bid] += self.simulate(state, hands, bid=bid)
        return max(totals, key=totals.get)

    def choose_card(self, state: GameState) -> Card:
        options = self.valid_cards(state)
        if len(options) == 1:
            return options[0]

        totals = [0] * len(options)
        for _ in range(self.simulations):
            # Every option is tried on the same imagined deal, so the comparison is fair
            hands = self.guess_hands(state)
            for i, card in enumerate(options):
                totals[i] += self.simulate(state, hands, card=card)
        return options[totals.index(max(totals))]

    # Cards that could be in an opponent's hand
    def unseen_cards(self, state: GameState) -> list[Card]:
        seen = self.hand.active_cards + [card for _, card in state.current_trick]
        for trick in state.finished_tricks:
            seen += [card for _, card in trick]
        if state.trump_card is not None:
            seen.append(state.trump_card)
        # Compared by value, because Deck() creates new Card objects
        seen_values = {(c.suit, c.number) for c in seen}
        return [c for c in Deck().cards
                if c.number >= LOWEST_NUMBER and (c.suit, c.number) not in seen_values]

    # Suits each player has shown to be out of: a player must follow suit, and must trump if they cannot
    def known_voids(self, state: GameState) -> dict[str, set[Suit]]:
        voids = {name: set() for name in state.players}
        for trick in state.finished_tricks + [state.current_trick]:
            for name, card in trick[1:]:
                led_suit = trick[0][1].suit
                if card.suit != led_suit:
                    voids[name].add(led_suit)
                    if card.suit != state.trump_suit:
                        voids[name].add(state.trump_suit)
        return voids

    # One random deal of the unseen cards that respects the known voids
    def guess_hands(self, state: GameState) -> dict[str, list[Card]]:
        unseen = self.unseen_cards(state)
        voids = self.known_voids(state)
        already_played = {name for name, _ in state.current_trick}
        cards_left = state.cards_per_player - len(state.finished_tricks)
        sizes = {name: cards_left - (name in already_played)
                 for name in state.players if name != self.name}

        for _ in range(DEAL_ATTEMPTS):
            hands = self.try_deal(unseen, sizes, voids)
            if hands is not None:
                return hands
        # Very tight constraints: ignore the voids instead of getting stuck
        return self.try_deal(unseen, sizes, {name: set() for name in sizes})

    def try_deal(self, unseen: list[Card], sizes: dict[str, int],
                 voids: dict[str, set[Suit]]) -> dict[str, list[Card]] | None:
        hands = {name: [] for name in sizes}
        free = dict(sizes)
        free[UNDEALT] = len(unseen) - sum(sizes.values())

        # Cards that fit in the fewest hands are placed first
        cards = random.sample(unseen, len(unseen))
        cards.sort(key=lambda card: sum(card.suit not in voids[name] for name in sizes))
        for card in cards:
            places = [p for p in free if free[p] > 0 and (p == UNDEALT or card.suit not in voids[p])]
            if not places:
                return None
            place = random.choices(places, [free[p] for p in places])[0]
            free[place] -= 1
            if place != UNDEALT:
                hands[place].append(card)
        return hands

    # Plays one imagined deal to the end, starting with the given bid or card, and returns the score.
    # Works on copies, so the real game is never changed.
    def simulate(self, state: GameState, hands: dict[str, list[Card]],
                 bid: int | None = None, card: Card | None = None) -> int:
        sim = replace(state, bids=dict(state.bids), tricks_won=dict(state.tricks_won),
                      current_trick=list(state.current_trick),
                      finished_tricks=list(state.finished_tricks))
        bots = {name: MediumBot(name) for name in state.players}
        for name, bot in bots.items():
            bot.hand.active_cards = list(self.hand.active_cards if name == self.name else hands[name])

        if bid is not None:
            sim.bids[self.name] = bid
            for name in sim.players:
                if name not in sim.bids:
                    sim.bids[name] = bots[name].choose_bid(sim)
        if card is not None:
            bots[self.name].hand.active_cards.remove(card)
            sim.current_trick.append((self.name, card))

        play_to_end(sim, bots)
        return round_score(sim.bids[self.name], sim.tricks_won.get(self.name, 0))


# Finishes a round that may already be in progress
def play_to_end(state: GameState, bots: dict[str, Bot]) -> None:
    leader = state.current_trick[0][0] if state.current_trick else state.players[0]
    while len(state.finished_tricks) < state.cards_per_player:
        first = state.players.index(leader)
        order = state.players[first:] + state.players[:first]
        for name in order[len(state.current_trick):]:
            card = bots[name].choose_card(state)
            bots[name].hand.active_cards.remove(card)
            state.current_trick.append((name, card))
        leader, _ = winning_play(state.current_trick, state.trump_suit)
        state.tricks_won[leader] = state.tricks_won.get(leader, 0) + 1
        state.finished_tricks.append(state.current_trick)
        state.current_trick = []