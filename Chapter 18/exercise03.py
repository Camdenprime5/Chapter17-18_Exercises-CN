#!/usr/bin/env python3

from collections import Counter


def can_spell(letters, word):
    """Check whether the available letters can spell word."""

    available = Counter(letters.lower())
    needed = Counter(word.lower())

    return needed <= available


def main():

    letters = 'table'

    print(
        "BELT:",
        can_spell(
            letters,
            'belt'
        )
    )

    print(
        "LATE:",
        can_spell(
            letters,
            'late'
        )
    )

    print(
        "BEET:",
        can_spell(
            letters,
            'beet'
        )
    )


if __name__ == '__main__':
    main()
