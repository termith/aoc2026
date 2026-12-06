import itertools

BUTTONS = list(
    map(
        lambda x: x.lstrip("[").rstrip("]"),
        ["[1]", "[*6]", "[8]", "[0->5]", "[/3]", "[oct]", "[bksp]", "[1->9]", "[*7]"],
    ),
)


def apply(x: int, button: str) -> int:
    res = x
    if button == "bksp":
        res //= 10
    elif "*" in button:
        res *= int(button[-1])
    elif "/" in button:
        res //= int(button[-1])
    elif "->" in button:
        res = int(str(res).replace(button[0], button[-1]))
    elif "oct" in button:
        res = int(oct(res)[2:])
    else:
        res = res * 10 + int(button[0])
    if res > 9999:
        return x
    return res


def part_one():
    result: set[int] = set()
    for i in range(1, 4):
        for combination in itertools.combinations_with_replacement(BUTTONS, i):
            for p in itertools.permutations(combination):
                res = 0
                for button in p:
                    res = apply(res, button)
                result.add(res)
    print(sum(result))

def part_two():
    result: set[int] = set()
    for i in range(len(BUTTONS) + 1):
        for combination in itertools.combinations_with_replacement(BUTTONS, i):
            for p in itertools.permutations(combination):
                res = 0
                for button in p:
                    res = apply(res, button)
                result.add(res)
    print(sum(result))


if __name__ == "__main__":
    part_one()
    part_two()
