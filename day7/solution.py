import re
from typing import Any

AT_PATTERN = r"(\w+)\sis at (\d+)\,(\d+)"
BETWEEN_PATTERN = r"(\w+) is between (\w+) and (\w+)"
DIFF_PATTERN = r"(\w+) is ([\+\-]\d+)\,([\+\-]\d+) from (\w+)"


def find_coords(locations: dict[str, Any], id_: str) -> tuple[int, int]:
    if locations[id_]["location"] is not None:
        return locations[id_]["location"]
    elif locations[id_]["instructions"]["type"] == "diff":
        source = find_coords(locations, locations[id_]["instructions"]["source"])
        locations[id_]["location"] = (
            source[0] + locations[id_]["instructions"]["X"],
            source[1] + locations[id_]["instructions"]["Y"],
        )
        return locations[id_]["location"]
    else:
        A = locations[id_]["instructions"]["A"]
        B = locations[id_]["instructions"]["B"]
        a_loc = find_coords(locations, A)
        b_loc = find_coords(locations, B)
        locations[id_]["location"] = (
            (a_loc[0] + b_loc[0]) // 2,
            (a_loc[1] + b_loc[1]) // 2,
        )
        return locations[id_]["location"]


def trace_coords(locations: dict[str, Any], id_: str) -> tuple[int, int]:
    if id_ not in locations:
        for k, v in locations.items():
            if v["instructions"]["type"] == "diff":
                
    if locations[id_]["location"] is not None:
        return locations[id_]["location"]
    elif locations[id_]["instructions"]["type"] == "diff":
        source = find_coords(locations, locations[id_]["instructions"]["source"])
        locations[id_]["location"] = (
            source[0] + locations[id_]["instructions"]["X"],
            source[1] + locations[id_]["instructions"]["Y"],
        )
        return locations[id_]["location"]
    else:
        A = locations[id_]["instructions"]["A"]
        B = locations[id_]["instructions"]["B"]
        a_loc = find_coords(locations, A)
        b_loc = find_coords(locations, B)
        locations[id_]["location"] = (
            (a_loc[0] + b_loc[0]) // 2,
            (a_loc[1] + b_loc[1]) // 2,
        )
        return locations[id_]["location"]

def parse_instructions(lines: list[str]) -> dict[str, Any]:
    instructions: dict[str, Any] = {}
    for line in lines:
        if m := re.match(AT_PATTERN, line):
            instructions[m[1]] = {
                "location": (int(m[2]), int(m[3])),
                "instructions": None,
            }
        elif m := re.match(BETWEEN_PATTERN, line):
            instructions[m[1]] = {
                "location": None,
                "instructions": {"type": "between", "A": m[2], "B": m[3]},
            }
        elif m := re.match(DIFF_PATTERN, line):
            instructions[m[1]] = {
                "location": None,
                "instructions": {
                    "type": "diff",
                    "X": int(m[2]),
                    "Y": int(m[3]),
                    "source": m[4],
                },
            }
    return instructions


def part_one():
    with open("./day7/input.txt") as f:
        lines = f.readlines()
    instructions = parse_instructions(lines)
    print(find_coords(instructions, "SHOVEL"))

def part_two():
    with open("./day7/input.txt") as f:
        lines = f.readlines()
    instructions = parse_instructions(lines)
    print(find_coords(instructions, "X"))


if __name__ == "__main__":
    part_one()
    part_two()
