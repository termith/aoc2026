def part_one():
    squares: set[
        tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]
    ] = set()
    with open("./day3/input.txt") as f:
        grid = f.readlines()
    for i in range(len(grid) - 1):
        for j in range(len(grid[i]) - 1):
            if grid[i][j] == "#":
                for k in range(1, min(len(grid) - i, len(grid[i]) - j)):
                    if (
                        grid[i + k][j + k] == "#"
                        and grid[i][j + k] == "#"
                        and grid[i + k][j] == "#"
                    ):
                        squares.add(((i, k), (i + k, j), (i, j + k), (i + k, j + k)))
    print(len(squares))


def part_two():
    squares: set[
        tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]
    ] = set()
    with open("./day3/input.txt") as f:
        grid = f.readlines()
    for i in range(len(grid) - 1):
        for j in range(len(grid[i]) - 1):
            if grid[i][j] == "#":
                for k in range(1, len(grid) - i):
                    for l in range(0, len(grid[i]) - j):
                        if (
                            i + l + k < len(grid)
                            and j - k >= 0
                            and grid[i + k][j + l] == "#"
                            and grid[i + k + l][j + l - k] == "#"
                            and grid[i + l][j - k] == "#"
                        ):
                            squares.add(
                                (
                                    (i + k, j + l),
                                    (i + k + l, j + l - k),
                                    (i + l, j - k),
                                    (i, j),
                                )
                            )
    print(len(squares))


if __name__ == "__main__":
    part_one()
    part_two()
