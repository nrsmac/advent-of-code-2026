# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///

from collections import Counter

MAP = {letter: i + 1 for i, letter in enumerate("roygbv")}


def main() -> None:
    # with open("./input.txt", "r") as f:
    # program = f.read()

    program = "vrvbvg"
    # TODO could become a generator
    track = "roygbv" * 10000

    total_distance = 0
    position = 0

    for instruction in program:
        distance = 0
        # print(f"{track[position]=}{instruction=}")
        if track[position] == instruction and distance == 0:
            position += 1
            distance += 1
        while track[position] != instruction:
            position += 1
            distance += 1
        total_distance += distance
        # print(f"{distance=} {total_distance=}")

    print(total_distance)

    # part 2
    remaining = Counter(program)

    # Pick remaining color with greatest forward distance
    for color, distance in MAP.keys():
        max_distance = max(max_distance, distance)

    # Add distance to total
    # Decrement counter
    # Make it same color


if __name__ == "__main__":
    main()
