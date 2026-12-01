from collections import Counter
from functools import reduce


def get_counter():
    with open("./input.txt") as f:
        lines = f.readlines()
        inventory = map(int, lines)
        return Counter(inventory)

def part_one():
    c = get_counter()
    result = reduce(lambda x, y: x * y, map(lambda x: x[0], c.most_common(3)))
    print(result)

def part_two():
    c = get_counter()
    elements = c.most_common()
    elements.sort(key=lambda x: x[1])
    result = reduce(lambda x, y: x * y, map(lambda x: x[0], elements[:3]))
    print(result)


if __name__ == "__main__":
    part_one()
    part_two()
