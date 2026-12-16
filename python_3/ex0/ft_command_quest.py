#!/usr/bin/env python3

import sys


def main() -> None:
    args: list[str] = sys.argv
    total: int = len(args)

    print("=== Command Quest ===")
    print(f"Program name: {args[0]}")
    if total == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {total - 1}")
        i: int = 1
        while i < total:
            print(f"Argument {i}: {args[i]}")
            i += 1
    print(f"Total arguments: {total}")


if __name__ == "__main__":
    main()
