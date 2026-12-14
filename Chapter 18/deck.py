#!/usr/bin/env python3

import random

from card import Card


class Deck:

    def __init__(self, cards):
        self.cards = cards

    @staticmethod
    def make_cards():
        cards = []

        for suit in range(4):
            for rank in range(2, 15):
                cards.append(Card(suit, rank))

        return cards

    def move_cards(self, other, num):
        for _ in range(num):
            card = self.take_card()
            other.put_card(card)

    def take_card(self):
        return self.cards.pop()

    def put_card(self, card):
        self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def sort(self):
        self.cards.sort()

    def __str__(self):
        return '\n'.join(
            str(card) for card in self.cards
        )
