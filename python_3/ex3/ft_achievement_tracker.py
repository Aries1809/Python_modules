#!/usr/bin/env python3

import random

ACHIEVEMENTS: list[str] = [
    "Crafting Genius", "World Savior", "Master Explorer",
    "Collector Supreme", "Untouchable", "Boss Slayer", "Strategist",
    "Unstoppable", "Speed Runner", "Survivor", "Treasure Hunter",
    "First Steps", "Sharp Mind", "Hidden Path Finder", "Night Owl",
    "Perfectionist",
]


def gen_player_achievements() -> set[str]:
    count: int = random.randint(7, 8)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()
    names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
    players: list[set[str]] = []
    for name in names:
        achievements: set[str] = gen_player_achievements()
        players.append(achievements)
        print(f"Player {name}: {achievements}")
    print()

    all_distinct: set[str] = set()
    for achievements in players:
        all_distinct = all_distinct.union(achievements)
    print(f"All distinct achievements: {all_distinct}")
    print()

    common: set[str] = players[0]
    for achievements in players:
        common = common.intersection(achievements)
    print(f"Common achievements: {common}")
    print()

    i: int = 0
    for name in names:
        others: set[str] = set()
        j: int = 0
        for achievements in players:
            if j != i:
                others = others.union(achievements)
            j += 1
        print(f"Only {name} has: {players[i].difference(others)}")
        i += 1
    print()

    full: set[str] = set(ACHIEVEMENTS)
    i = 0
    for name in names:
        print(f"{name} is missing: {full.difference(players[i])}")
        i += 1


if __name__ == "__main__":
    main()
