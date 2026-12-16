#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        line: str = input(
            "Enter new coordinates as floats in format 'x,y,z': ")
        try:
            sx, sy, sz = line.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        coords: list[float] = []
        valid: bool = True
        for part in (sx, sy, sz):
            part = part.strip()
            try:
                coords.append(float(part))
            except ValueError as e:
                print(f"Error on parameter '{part}': {e}")
                valid = False
                break
        if valid:
            return (coords[0], coords[1], coords[2])


def distance(a: tuple[float, float, float],
             b: tuple[float, float, float]) -> float:
    return math.sqrt((b[0] - a[0]) ** 2
                     + (b[1] - a[1]) ** 2
                     + (b[2] - a[2]) ** 2)


def main() -> None:
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    first: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {first}")
    x, y, z = first
    print(f"It includes: X={x}, Y={y}, Z={z}")
    center: tuple[float, float, float] = (0.0, 0.0, 0.0)
    print(f"Distance to center: {round(distance(center, first), 4)}")
    print()
    print("Get a second set of coordinates")
    second: tuple[float, float, float] = get_player_pos()
    print("Distance between the 2 sets of coordinates: "
          f"{round(distance(first, second), 4)}")


if __name__ == "__main__":
    main()
