#!/usr/bin/env python3


def fibonacci(n):
    return (
        0
        if n == 0
        else (
            1
            if n == 1
            else fibonacci(n - 1)
            + fibonacci(n - 2)
        )
    )


def main():

    for n in range(11):
        print(
            f"fibonacci({n}) =",
            fibonacci(n)
        )


if __name__ == '__main__':
    main()
