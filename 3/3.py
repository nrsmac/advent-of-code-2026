# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///

from collections import namedtuple

test_square = """#..#
.##.
.##.
#..#"""
test_square = """..#..
.....
#...#
.....
..#.."""
with open("./input.txt") as f:
    grid = f.read().splitlines()


grid = test_square.splitlines()
def part_1():
    squares = 0
    for y, line in enumerate(grid):
        for x_1, val_1 in enumerate(line):
            if val_1 == ".":
                continue

            # create 2nd pointer and iterate through remainder of list
            for i, val_2 in enumerate(line[x_1 + 1 :]):
                if val_2 == ".":
                    continue
                x_2 = i + x_1 + 1
                dist = x_2 - x_1
                print(f"{y=}:{x_1=},{x_2}")
                # Make sure we're not too far down
                if dist + y < len(grid):
                    # Check for two lower corners
                    # (current, y+dist) and (prev, y+dist)
                    if grid[y + dist][x_1] == "#" and grid[y + dist][x_2] == "#":
                        squares += 1
    print(squares)


def part_2():
    squares = 0
    for y, line in enumerate(grid):
        for x_1, val_1 in enumerate(line):
            if val_1 == ".":
                continue

            # create 2nd pointer and iterate through remainder of list
            for i, val_2 in enumerate(line[x_1 + 1 :]):
                if val_2 == ".":
                    continue
                x_2 = i + x_1 + 1
                dist = x_2 - x_1
                print(f"{y=}:{x_1=},{x_2}")
                # Make sure we're not too far down
                if dist + y < len(grid):
                    # Check for two lower corners
                    # (current, y+dist) and (prev, y+dist)
                    if grid[y + dist][x_1] == "#" and grid[y + dist][x_2] == "#":
                        squares += 1
    print(squares)


def main():
    part_1()
    # part_2()


if __name__ == "__main__":
    main()
