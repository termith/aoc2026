import itertools

def part_one():
    result = 0
    with open('./day4/input.txt') as f:
        barcodes = f.readlines()
    for code in barcodes:
        code = code.rstrip('\n').rstrip('?')
        if len(code) < 2:
            result += 1
            continue
        filled: set[int] = set()
        for i, l in enumerate(code):
            if l != '?':
                filled.add(i)
        for pattern_length in range(1, len(code) + 1):
            found = False
            for p in itertools.combinations_with_replacement("roygbv", pattern_length):
                for pattern in itertools.permutations(p):
                    mul = len(code) // pattern_length + 1
                    test = ''.join(list(pattern)) * mul
                    for i in filled:
                        if test[i] != code[i]:
                            break
                    else:
                        found = True
                        break
            if found:
                result += pattern_length
                break 
    print(result)

def part_two():
    result = 0
    with open('./day4/input.txt') as f:
        barcodes = f.readlines()
        code = ''.join(map(lambda x: x.strip('\n'), barcodes))
        filled: set[int] = set()
        for i, l in enumerate(code):
            if l != '?':
                filled.add(i)
        for pattern_length in range(1, len(code) + 1):
            found = False
            for p in itertools.combinations_with_replacement("roygbv", pattern_length):
                for pattern in itertools.permutations(p):
                    mul = len(code) // pattern_length + 1
                    test = ''.join(list(pattern)) * mul
                    for i in filled:
                        if test[i] != code[i]:
                            break
                    else:
                        found = True
                        break
            if found:
                result += pattern_length
                break 
    print(result)


if __name__ == '__main__':
    # part_one()
    part_two()