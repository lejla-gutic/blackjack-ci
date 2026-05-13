from includes.common import get_value_of_players_hand, get_value_of_dealers_hand
from includes.playingcard import PlayingCard
from includes.carddecks import CardDecks

def benchmark_players_hand():
    hand = [PlayingCard(1, 0), PlayingCard(13, 1), PlayingCard(8, 2)]
    for _ in range(5000):
        get_value_of_players_hand(hand)

def benchmark_dealers_hand():
    hand = [PlayingCard(1, 0), PlayingCard(5, 1), PlayingCard(1, 2), PlayingCard(4, 3)]
    for _ in range(5000):
        get_value_of_dealers_hand(hand)

def benchmark_carddeck():
    for _ in range(200):
        deck = CardDecks(4)
        deck.length()

if __name__ == "__main__":
    benchmark_players_hand()
    benchmark_dealers_hand()
    benchmark_carddeck()