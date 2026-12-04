import numpy

FILE="test.txt"
FILE="data.txt"

def dbg(x):
    print(x)
    return x

def load_data():
    lines = []
    with open(FILE, "r") as f:
        for line in f:
            lines.append(line.strip())

    return lines

def create_inst_gen(symbols, symbols_pos, wild_card_pos, i):
    configuration = [0] * i
    for k, v in symbols_pos.items():
        configuration[k] = symbols.index(v)

    for n in range(len(symbols_pos) ** len(wild_card_pos)):
        repr = numpy.base_repr(n, base=len(symbols), padding=len(wild_card_pos))
        for j, idx in enumerate(wild_card_pos):
            configuration[idx] = int(repr[j])
        yield "".join([symbols[configuration[j]] for j in range(i)])

def check_match(instruction, line):
    n = len(instruction)
    for i in range(len(line)):
        c = line[i]
        if c != "?" and c != instruction[i % n]: return False
    return True

def chunkstring(s, size):
    return (s[i:size+i] for i in range(0, len(s), size))

def find_symbol_wildcard_pos(line, i):
    symbol_pos = {}
    for chunk in chunkstring(line, i):
        for idx, c in enumerate(chunk):
            if c == "?": continue

            if idx in symbol_pos and symbol_pos[idx] != c:
                raise Exception

            symbol_pos[idx] = c
    wild_card_pos = [j for j in range(i) if j not in symbol_pos]
    return symbol_pos, wild_card_pos

def get_inst_len(line) -> int:
    if len(set(line)) == 1 or len(set(line)) == 2 and "?" in line:
        return 1

    symbols = set(line)
    symbols.discard("?")
    for i in range(2, len(line) + 1):
        try: symbol_pos, wild_card_pos = find_symbol_wildcard_pos(line, i)
        except Exception: continue

        inst_gen = create_inst_gen(list(symbols), symbol_pos, wild_card_pos, i)
        while True:
            try:
                instruction = next(inst_gen)
            except StopIteration:
                break

            if check_match(instruction, line):
                return i
    return 0

def solve_1(data):
    return sum([get_inst_len(line) for line in data])

def solve_2(data):
    return get_inst_len("".join(data))

def main():
    data = load_data()
    print(f"Solution 1: {solve_1(data)}")
    print(f"Solution 1: {solve_2(data)}")

if __name__ == "__main__":
    main()
