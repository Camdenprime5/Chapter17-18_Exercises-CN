#!/usr/bin/env python3

from card import Card
from deck import Deck


class Trick(Deck):
    """Represents a trick in contract bridge."""

    def __init__(self, cards):
        super().__init__(cards)

    def find_winner(self):
        """Return the index of the card that wins the trick."""

        if not self.cards:
            return None

        winner = 0
        led_suit = self.cards[0].suit

        for i in range(1, len(self.cards)):
            card = self.cards[i]
            winning_card = self.cards[winner]

            if (
                card.suit == led_suit
                and card.rank > winning_card.rank
            ):
                winner = i

        return winner


def main():

    cards = [
        Card(1, 3),
        Card(1, 10),
        Card(1, 12),
        Card(2, 13)
    ]

    trick = Trick(cards)

    print(trick)
    print("Winning index:", trick.find_winner())


if __name__ == '__main__':
    main()
