#!/usr/bin/env python3


def uses_none(word, forbidden):
    """Return True if word contains none of the forbidden letters."""

    word_letters = set(word.lower())
    forbidden_letters = set(forbidden.lower())

    return not (
        word_letters
        & forbidden_letters
    )


def main():

    print(
        uses_none(
            'Apple',
            'cdmntr'
        )
    )

    print(
        uses_none(
            'Hello',
            'aeiouy'
        )
    )


if __name__ == '__main__':
    main()
