#!/usr/bin/env python3

from hand import Hand


class PokerHand(Hand):
    """Represents a poker hand."""

    def __init__(self, player_name='', cards=None):

        if player_name:
            label = f"{player_name}'s poker hand"
        else:
            label = 'Poker hand'

        super().__init__(label, cards)

    def get_suit_counts(self):
        counter = {}

        for card in self.cards:
            counter[card.suit] = (
                counter.get(card.suit, 0) + 1
            )

        return counter

    def get_rank_counts(self):
        counter = {}

        for card in self.cards:
            counter[card.rank] = (
                counter.get(card.rank, 0) + 1
            )

        return counter

    def has_flush(self):
        """Return True if at least five cards have the same suit."""

        return any(
            count >= 5
            for count
            in self.get_suit_counts().values()
        )

    def has_straight(self):
        """Return True if the hand contains five consecutive ranks."""

        ranks = set(
            self.get_rank_counts()
        )

        if 14 in ranks:
            ranks.add(1)

        consecutive = 0

        for rank in range(1, 15):
            if rank in ranks:
                consecutive += 1

                if consecutive >= 5:
                    return True
            else:
                consecutive = 0

        return False

    def partition(self):
        """Create one PokerHand for each suit."""

        hands = [
            PokerHand()
            for _ in range(4)
        ]

        for card in self.cards:
            hands[card.suit].put_card(card)

        return hands

    def has_straight_flush(self):
        """Return True if one suit contains a straight."""

        return any(
            hand.has_straight()
            for hand in self.partition()
        )

    def has_pair(self):
        """Return True if at least two cards have the same rank."""

        return any(
            count >= 2
            for count
            in self.get_rank_counts().values()
        )

    def has_full_house(self):
        """Return True if the hand contains a three-of-a-kind and a pair."""

        counts = sorted(
            self.get_rank_counts().values(),
            reverse=True
        )

        return (
            len(counts) >= 2
            and counts[0] >= 3
            and counts[1] >= 2
        )


def main():

    from card import Card

    print("-" * 60)
    print("FLUSH TEST")

    cards = [
        Card(1, 3),
        Card(1, 6),
        Card(1, 8),
        Card(1, 10),
        Card(1, 12)
    ]

    hand = PokerHand('Camden', cards)

    print(hand)
    print("Has flush?", hand.has_flush())

    print("-" * 60)
    print("STRAIGHT TEST")

    cards = [
        Card(0, 5),
        Card(1, 6),
        Card(2, 7),
        Card(3, 8),
        Card(0, 9)
    ]

    hand = PokerHand('Camden', cards)

    print(hand)
    print("Has straight?", hand.has_straight())

    print("-" * 60)
    print("ACE-LOW STRAIGHT TEST")

    cards = [
        Card(0, 14),
        Card(1, 2),
        Card(2, 3),
        Card(3, 4),
        Card(0, 5)
    ]

    hand = PokerHand('Camden', cards)

    print(hand)
    print("Has straight?", hand.has_straight())

    print("-" * 60)
    print("STRAIGHT FLUSH TEST")

    cards = [
        Card(2, 2),
        Card(2, 3),
        Card(2, 4),
        Card(2, 5),
        Card(2, 6)
    ]

    hand = PokerHand('Camden', cards)

    print(hand)
    print("Has flush?", hand.has_flush())
    print("Has straight?", hand.has_straight())
    print("Has straight flush?", hand.has_straight_flush())

    print("-" * 60)
    print("PAIR TEST")

    cards = [
        Card(0, 2),
        Card(1, 2),
        Card(2, 6),
        Card(3, 8),
        Card(0, 10)
    ]

    hand = PokerHand('Camden', cards)

    print(hand)
    print("Has pair?", hand.has_pair())

    print("-" * 60)
    print("FULL HOUSE TEST")

    cards = [
        Card(0, 10),
        Card(1, 10),
        Card(2, 10),
        Card(0, 5),
        Card(1, 5)
    ]

    hand = PokerHand('Camden', cards)

    print(hand)
    print("Has full house?", hand.has_full_house())


if __name__ == '__main__':
    main()
