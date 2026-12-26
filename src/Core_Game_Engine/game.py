from submodul_Alexia.bots import GameState, winning_play, round_score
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
		self.number_cards = [] # List that stores the number of cards per player for every round

		self.number_cards[0:4] = (1, 1, 1, 1)
		for i in range (2, 8):
			self.number_cards.append(i)
		self.number_cards[10:14] = (8, 8, 8, 8)
		for i in range(7, 1, -1):
			self.number_cards.append(i)
		self.number_cards[20:24] = (1, 1, 1, 1)


	def deal_and_set_trump(self):
		cards_count = self.number_cards.pop(0)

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

		# Reset tricks won for a new round
		for p in self.players:
			self.state.tricks_won[p.name] = 0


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


	def bid(self, player: Player, bid: int) -> bool:
		# Validate the argument
		if bid < 0 or bid > self.state.cards_per_player:
			return False

		# Last player has a restriction
		# Their bid cannot make the sum of bids equal to the number of cards per player
		if len(self.state.bids) == (len(self.players) - 1):
			sum_bids = 0
			for i in self.state.bids.values():
				sum_bids += i

			# The condition is not met
			if (sum_bids + bid) == self.state.cards_per_player:
				return False

		# Store the valid bid
		self.state.bids[player.name] = bid

		return True


	def end_of_trick(self):
		# Determine the winner
		winner = winning_play(self.state.current_trick, self.state.trump_suit)

		# Mark the win in the tricks_won dictionary
		self.state.tricks_won[winner[0]] += 1

		# Save the current trick because the difficult bot uses this information
		self.state.finished_tricks.append(self.state.current_trick)

		# Reset the current trick
		self.state.current_trick = []


	def end_of_round(self) -> list[Player] | None:
		# Determine the score for every player
		for p in self.players:
			player_score = round_score(self.state.bids[p.name], self.state.tricks_won[p.name])

			# Store the score
			self.total_scores[p.name] += player_score

		# Cycle through the players
		first = self.players[0]
		for i in range(len(self.players) - 1):
			self.players[i] = self.players[i + 1]

		self.players[len(self.players) - 1] = first

		# Change the number of cards for the next round (if any)
		if self.number_cards:
			return None

		# The game has come to an end
		# Determine the winner
	
		# If a player has exaclty 0 points by the end of the game they win by default
		max = self.total_scores[self.players[0].name]
		winners = []

		for p in self.players:
			if self.total_scores[p.name] == 0:
				winners.append(p)

		if winners:
			return winners

		# There were not any players with 0 points
		for p in self.players:
			if self.total_scores[p.name] == max:
				winners.append(p)
			if self.total_scores[p.name] > max:
				max = self.total_scores[p.name]
				winners.clear()
				winners.append(p)

		return winners