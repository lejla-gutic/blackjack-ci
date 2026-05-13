import unittest
from includes.common import is_possible_split, can_double_bet, is_cut_passed
from includes.playingcard import PlayingCard
from includes.carddecks import CardDecks


class TestCommonFunctions(unittest.TestCase):

    def test_is_possible_split_true(self):
        cards = [PlayingCard(5, 0), PlayingCard(5, 1)]
        self.assertTrue(is_possible_split(cards))

    def test_is_possible_split_false(self):
        cards = [PlayingCard(5, 0), PlayingCard(7, 1)]
        self.assertFalse(is_possible_split(cards))

    def test_can_double_bet_true(self):
        bets = [[10]]
        cash = 20
        self.assertTrue(can_double_bet(bets, cash))

    def test_can_double_bet_false(self):
        bets = [[50]]
        cash = 20
        self.assertFalse(can_double_bet(bets, cash))

    def test_is_cut_passed_true(self):
        deck = CardDecks(1)
        # ispraznimo deck skoro do kraja
        for _ in range(45):
            deck.pop()
        self.assertTrue(is_cut_passed(deck))

    def test_is_cut_passed_false(self):
        deck = CardDecks(1)
        self.assertFalse(is_cut_passed(deck))


if __name__ == "__main__":
    unittest.main()