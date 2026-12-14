#!/usr/bin/env python3

from deck import Deck


class Hand(Deck):
    """Represents a hand of playing cards."""

    def __init__(self, label='', cards=None):

        if cards is None:
            cards = []

        super().__init__(cards)

        self.label = label
