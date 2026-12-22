# Lets the bots play without the real engine. Run from the src folder:
#   python -m submodul_Alexia.demo_bots          one round, shown trick by trick
#   python -m submodul_Alexia.demo_bots 200      200 full games, average score per bot
import random
import sys

from Core_Game_Engine.core import Deck
from submodul_Alexia.bots import (LOWEST_NUMBER, DifficultBot, EasyBot, GameState,
                                  MediumBot, round_score, winning_play)


def play_round(bots, cards_per_player, verbose=False):
    deck = [c for c in Deck().cards if c.number >= LOWEST_NUMBER]
    random.shuffle(deck)
    for bot in bots:
        bot.hand.active_cards = [deck.pop() for _ in range(cards_per_player)]
    # With 8 cards each the deck is empty, so there is no trump
    trump_card = deck.pop() if deck else None
    trump_suit = trump_card.suit if trump_card else None

    state = GameState(cards_per_player, trump_suit, [bot.name for bot in bots], trump_card)
    for bot in bots:
        bid = bot.choose_bid(state)
        assert bid in bot.valid_bids(state), "illegal bid"
        state.bids[bot.name] = bid
        state.tricks_won[bot.name] = 0
    if verbose:
        print("Trump:", trump_suit.name if trump_suit else "none", "| Bids:", state.bids)

    order = list(bots)
    for _ in range(cards_per_player):
        state.current_trick = []
        for bot in order:
            card = bot.choose_card(state)
            assert any(card is c for c in bot.valid_cards(state)), "illegal card"
            bot.hand.active_cards.remove(card)
            state.current_trick.append((bot.name, card))
        winner, _ = winning_play(state.current_trick, trump_suit)
        state.tricks_won[winner] += 1
        state.finished_tricks.append(state.current_trick)
        if verbose:
            cards = ", ".join(f"{n}: {c.number.name} {c.suit.name}" for n, c in state.current_trick)
            print(f"{cards}  -> {winner}")
        first = next(i for i, b in enumerate(order) if b.name == winner)
        order = order[first:] + order[:first]
    return state


# One game = one round of each size from 1 to 8; the first player changes every round
def play_game(bots):
    scores = {bot.name: 0 for bot in bots}
    start = random.randrange(len(bots))
    for cards_per_player in range(1, 9):
        first = (start + cards_per_player) % len(bots)
        state = play_round(bots[first:] + bots[:first], cards_per_player)
        for name in scores:
            scores[name] += round_score(state.bids[name], state.tricks_won[name])
    return scores


if __name__ == "__main__":
    bots = [EasyBot("Easy"), MediumBot("Medium1"), MediumBot("Medium2"), DifficultBot("Difficult")]
    if len(sys.argv) > 1:
        games = int(sys.argv[1])
        totals = {bot.name: 0 for bot in bots}
        for _ in range(games):
            for name, score in play_game(bots).items():
                totals[name] += score
        for name, total in totals.items():
            print(f"{name:10} {total / games:6.1f} points per game")
    else:
        final = play_round(bots, 4, verbose=True)
        print("Tricks won:", final.tricks_won)