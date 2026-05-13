import unittest
from includes.common import get_value_of_players_hand, is_possible_split, can_double_bet
from includes.playingcard import PlayingCard
from includes.carddecks import CardDecks
from unittest.mock import patch

class TestBlackjack(unittest.TestCase):

    def setUp(self):
        self.card_10 = PlayingCard(10, 0)
        self.card_9 = PlayingCard(9, 1)
        self.ace = PlayingCard(1, 2)
        self.king = PlayingCard(13, 3)
        self.eight_1 = PlayingCard(8, 0)
        self.eight_2 = PlayingCard(8, 1)


    # happy tests
    def test_player_hand_values(self):
        test_cases = [
            ([self.card_10, self.card_9], 19),
            ([self.ace, self.king], 21),
        ]

        for hand, expected in test_cases:
            with self.subTest(hand=hand, expected=expected):
                self.assertEqual(get_value_of_players_hand(hand), expected)

    def test_split_possible_for_equal_ranks(self):
        hand = [self.eight_1, self.eight_2]
        self.assertTrue(is_possible_split(hand))

    def test_double_bet_possible_with_sufficient_cash(self):
        player_bets = [[50]]
        player_cash = 100

        self.assertTrue(can_double_bet(player_bets, player_cash))


    # invalid input tests
    def test_invalid_playing_card_inputs(self):
        invalid_cases = [
            ("A", 1),
            (5, 10),
            (20, 1),
        ]

        for rank, suit in invalid_cases:
            with self.subTest(rank=rank, suit=suit):
                with self.assertRaises(SystemExit):
                    PlayingCard(rank, suit)

    def test_split_not_possible_with_more_than_two_cards(self):
        hand = [
            PlayingCard(8,0),
            PlayingCard(8,1),
            PlayingCard(8,2)
        ]
        self.assertFalse(is_possible_split(hand))

    def test_get_value_of_players_hand_with_invalid_card_type(self):
        with self.assertRaises(AssertionError):
            get_value_of_players_hand(["not", "cards"])


    # edge-case tests
    def test_ace_changes_from_11_to_1_to_avoid_bust(self):
        hand = [self.ace, self.card_9, self.eight_1]
        self.assertEqual(get_value_of_players_hand(hand), 18)

    def test_double_bet_possible_when_cash_equals_bet(self):
        player_bets = [[50]]
        player_cash = 50

        self.assertTrue(can_double_bet(player_bets, player_cash))


    # mock test
    @patch("includes.carddecks.CardDecks.pop") 
    def test_mocked_pop_returns_expected_value(self, mock_pop):

        mock_pop.side_effect = [
            PlayingCard(1, 0),
            PlayingCard(13, 1)
        ]

        deck = CardDecks(1)

        hand = [deck.pop(), deck.pop()]

        value = get_value_of_players_hand(hand)

        self.assertEqual(value, 21)