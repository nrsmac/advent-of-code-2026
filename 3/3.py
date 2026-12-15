# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///

from collections import namedtuple

test_square = """#.#.#
.....
#.#.#
.....
#.#.#"""

Corner = namedtuple("corner", ["x", "y"])


class Square:
    def __init__(self):
        self.corners: list[Corner] = []

    def __init__(self, corner):
        self.corners: list[Corner] = [corner]

    def get_all_x(self) -> list[int]:
        return [corner.x for corner in self.corners]

    def get_all_y(self) -> list[int]:
        return [corner.y for corner in self.corners]

    def is_valid_corner(self, corner: Corner):
        return (
            True
            if (corner.x in self.get_all_x() or corner.y in self.get_all_y())
            else False
        )

    def is_complete(self):
        return True if len(self.corners) == 4 else False

    def add_corner(self, corner):
        if self.is_complete():
            raise ValueError("Square is full")
        self.corners.append(corner)

    def __str__(self):
        return f"{self.corners=}"

    def __repr__(self):
        return f"{self.corners=}"


squares = []

points = set()
def main():
    grid = test_square
    squares = []
    for y, line in enumerate(grid.splitlines()):
        for x, elem in enumerate(line):
            if elem == "#":
                points.add(Corner(x,y))

                # corner = Corner(x, y)
                # if not squares:
                #     squares = [Square(corner)]
                #     continue
                # 
                # added_to_existing=False
                # for square in squares:
                #     if square.is_valid_corner(corner) and not square.is_complete():
                #         square.add_corner(corner)
                #         added_to_existing = True

                # if not added_to_existing:
                #     squares.append(Square(corner))
                        

    # print(len([square for square in squares if square.is_complete()]))
    print(points)


if __name__ == "__main__":
    main()
