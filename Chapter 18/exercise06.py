#!/usr/bin/env python3

from time import perf_counter


def binomial_coeff(n, k):
    """Compute n choose k with nested conditional expressions."""

    return (
        1
        if k == 0
        else (
            0
            if n == 0
            else (
                binomial_coeff(
                    n - 1,
                    k
                )
                +
                binomial_coeff(
                    n - 1,
                    k - 1
                )
            )
        )
    )


def binomial_coeff_memo(
    n,
    k,
    memo=None
):
    """Memoized version of binomial_coeff."""

    if memo is None:
        memo = {}

    key = (n, k)

    if key not in memo:
        memo[key] = (
            1
            if k == 0
            else (
                0
                if n == 0
                else (
                    binomial_coeff_memo(
                        n - 1,
                        k,
                        memo
                    )
                    +
                    binomial_coeff_memo(
                        n - 1,
                        k - 1,
                        memo
                    )
                )
            )
        )

    return memo[key]


def main():

    n = 10
    k = 4

    print("Normal version:")

    start = perf_counter()
    value = binomial_coeff(n, k)
    end = perf_counter()

    print(value)
    print("Elapsed time:", end - start)

    print()
    print("Memoized version:")

    start = perf_counter()
    value = binomial_coeff_memo(n, k)
    end = perf_counter()

    print(value)
    print("Elapsed time:", end - start)


if __name__ == '__main__':
    main()
