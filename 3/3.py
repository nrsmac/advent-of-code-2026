# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///

from collections import namedtuple

test_square = """#####
#####
#####
#####
#####"""

def main():
    squares = 0
    with open('./input.txt') as f:
        grid = f.read().splitlines()
    grid = test_square.splitlines()
    prev_x = None
    for y, line in enumerate(grid):
        for x, current in enumerate(line):
            if current == ".": continue
            if prev_x == None:
                prev_x = x
                continue
            dist = x - prev_x
            print(x, y, dist)
            # Make sure we're not too far down
            if dist + y < len(grid):
                # Check for two lower corners
                # (current, y+dist) and (prev, y+dist)
                if grid[y+dist][x] == '#' and grid[y+dist][prev_x]== '#':
                    squares += 1
            prev_x = x
    print(squares)


if __name__ == "__main__":
    main()
