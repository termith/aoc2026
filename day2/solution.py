from collections import Counter

WAYPOINTS = {l: i for i, l in enumerate("roygbv")}
FURTHEST = {
    'r': "rvbgyo",
    "o": "orvbgy",
    "y": "yorvbg",
    "g": "gyorvb",
    "b": "bgyorv",
    "v": "vbgyor",
}

def find_distance(start: int, finish: int):
    if start < finish:
        return finish - start
    else:
        return len(WAYPOINTS) - (start - finish)

def part_one():
    with open("./input.txt") as f:
        program = f.read()

    current = "r"
    result = 0
    for wp in program:
        result += find_distance(WAYPOINTS[current], WAYPOINTS[wp])
        current = wp
    print(result)


def part_two():
    with open("./input.txt") as f:
        program = f.read()
    c = Counter(program)
    result = 0
    current = 'r'
    steps = len(program)
    while steps != 0:
        for f in FURTHEST[current]:
            if c[f] != 0:
                c[f] -= 1
                result += find_distance(WAYPOINTS[current], WAYPOINTS[f])
                current = f
                steps -= 1
                break
    print(result)



if __name__ == "__main__":
    part_one()
    part_two()
