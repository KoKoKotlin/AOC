from collections import Counter
from functools import reduce

FILE = "test.txt"
FILE = "data.txt"

def dbg(x):
    print(x)
    return x

def load_data():
    lines = []
    with open(FILE, "r") as f:
        for line in f:
            lines.append(line.strip())

    return lines

def solve_1(data):
    return reduce(lambda acc, x: acc * int(x[0]), sorted(Counter(data).items(), key=lambda x: x[1], reverse=True)[0:3], 1)

def solve_2(data):
    return reduce(lambda acc, x: acc * int(x[0]), sorted(Counter(data).items(), key=lambda x: x[1])[0:3], 1)

def main():
    data = load_data()
    print(f"Solution 1: {solve_1(data)}")
    print(f"Solution 1: {solve_2(data)}")

if __name__ == "__main__":
    main()
