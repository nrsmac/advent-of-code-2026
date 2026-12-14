# /// script
# requires-python = ">=3.13"
# dependencies = ['requests']
# ///

import requests
import math
from collections import Counter

def main() -> None:


    with open('1_input.txt', 'r') as f:
        puzzle_input = f.read().split('\n')[:-2]
    c = Counter(puzzle_input)
    print(f"most common: {math.prod([int(_id) for _id,_ in c.most_common(n=3)])}")
    print(f"least common: {math.prod([int(_id) for _id,_ in c.most_common()[:-3-1:-1]])}")


if __name__ == "__main__":
    main()
