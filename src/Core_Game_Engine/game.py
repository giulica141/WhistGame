from submodul_Alexia.bots import GameState
from Core_Game_Engine.core import Player, Card, Deck

class Game:
	# Constructor
	def __init__(self, players: list[Player]):
		self.total_scores: dict[str, int] = {}

		for i in players:
			self.total_scores[i.name] = 0

		self.players = players
		self.deck = Deck()
		self.state = None # GameState() one per round

	def deal_and_set_trump(self, cards_count: int):
		# List of players' names to send as an argument to GameState()
		players_names = []
		for p in self.players:
			players_names.append(p.name)

		# Create a new instance of GameState
		self.state = GameState(cards_per_player=cards_count, trump_suit=None, players=players_names)

		trump = self.deck.deal(self.players, cards_count)
		self.state.trump_card = trump

		if trump is None:
			self.state.trump_suit = None
		else:
			self.state.trump_suit = trump.suit

	def play_card(self, player: Player, card: Card) -> bool:
		# Get the valid plays
		valid_cards = player.hand.get_valid_cards(self.state.led_suit, self.state.trump_suit)

		if card not in valid_cards:
			return False

		# Remove the card from the player's active cards
		player.hand.remove(card)

		# Add the trick for this player
		self.state.current_trick.append((player.name, card))

		return True