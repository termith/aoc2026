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
    for pattern_length in range(1, len(code)):
        start = 0
        finish = start + pattern_length
        pattern = list(code[start:finish])
        stop = False
        while start < len(code) and not stop:
            if finish >= len(code):
                finish = len(code) - 1
            for i in range(pattern_length):
                if start + i >= len(code):
                    continue
                a = pattern[i]
                b = code[start+i]
                if a == b or (b == '?' and a != '?'):
                    continue
                elif a == '?' and b != '?':
                    pattern[i] = b
                else:
                    stop = True
                    break     
            else:
                if finish == len(code) - 1:
                    result = pattern_length
                    stop = True
                    break
            start += pattern_length
            finish += pattern_length
        if result != 0:
            print(result)
            break
            
if __name__ == '__main__':
    # part_one()
    part_two()