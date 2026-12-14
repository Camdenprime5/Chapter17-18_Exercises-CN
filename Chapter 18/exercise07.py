#!/usr/bin/env python3

from deck import Deck


class Exercise07(Deck):

    def __str__(self):
        """Return the cards on separate lines using a generator expression."""

        return '\n'.join(
            str(card)
            for card in self.cards
        )


def main():

    cards = Exercise07.make_cards()
    deck = Exercise07(cards)

    print(deck)


if __name__ == '__main__':
    main()
