#!/usr/bin/env python3

from collections import defaultdict

from card import Card
from poker_hand import PokerHand


class Exercise04(PokerHand):

    def partition(self):
        """Make one hand for each suit using defaultdict."""

        hands = defaultdict(PokerHand)

        for card in self.cards:
            hands[card.suit].put_card(card)

        return hands


def main():

    cards = [
        Card(0, 2),
        Card(0, 5),
        Card(1, 7),
        Card(2, 10),
        Card(2, 12),
        Card(3, 8),
        Card(3, 14)
    ]

    hand = Exercise04(
        'Camden',
        cards
    )

    print("Original hand:")
    print(hand)
    print("-" * 60)

    suit_hands = hand.partition()

    for suit, suit_hand in suit_hands.items():
        print(Card.suit_names[suit])
        print(suit_hand)
        print("-" * 60)


if __name__ == '__main__':
    main()
