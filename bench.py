"""Timing experiment for list membership, binary search and set membership."""

import random
import time

from algorithms import binary_search


def main():
    print("n linear_seconds binary_seconds set_seconds")
    for n in (1_000, 10_000, 100_000, 1_000_000):
        items = list(range(n))
        set_items = set(items)
        targets = [random.randrange(n) for _ in range(500)]

        start = time.perf_counter()
        for target in targets:
            target in items
        linear_seconds = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            binary_search(items, target)
        binary_seconds = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            target in set_items
        set_seconds = time.perf_counter() - start

        print(
            "{} {:.6f} {:.6f} {:.6f}".format(
                n, linear_seconds, binary_seconds, set_seconds
            )
        )


if __name__ == "__main__":
    main()
