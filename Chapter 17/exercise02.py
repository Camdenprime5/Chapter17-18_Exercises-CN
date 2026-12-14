#!/usr/bin/env python3

from card import Card
from trick import Trick


cards = [
    Card(1, 3),
    Card(1, 10),
    Card(1, 12),
    Card(2, 13)
]

trick = Trick(cards)

print(trick)
print("Winning index:", trick.find_winner())
