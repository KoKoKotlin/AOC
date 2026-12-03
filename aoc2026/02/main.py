
from collections import Counter

FILE="test.txt"
FILE="data.txt"

def dbg(x):
    print(x)
    return x

WAYPOINT_ORDER = ["r", "o", "y", "g", "b", "v"]

def load_data():
    commands = []
    with open(FILE, "r") as f:
        for c in next(f).strip():
            commands.append(WAYPOINT_ORDER.index(c))
    return commands

def solve_1(commands):
    current_pos = 0
    total_distance = 0
    for next_pos in commands:
        if next_pos > current_pos:
            total_distance += next_pos - current_pos
        else:
            total_distance += next_pos - current_pos + 6
        current_pos = next_pos
    return total_distance

def solve_2(data):
    current_pos = 0
    total_distance = 0
    command_storage = [data[i] for i in range(6)]
    while True:
        next_pos = None
        for i in range(6):
            v = current_pos - i
            if v < 0: v += 6
            if command_storage[v] > 0:
                command_storage[v] -= 1
                next_pos = v
                break
        if next_pos == None: break

        if next_pos > current_pos:
            total_distance += next_pos - current_pos
        else:
            total_distance += next_pos - current_pos + 6
        current_pos = next_pos
    return total_distance

def main():
    data = load_data()
    print(f"Solution 1: {solve_1(data)}")
    print(f"Solution 1: {solve_2(Counter(data))}")

if __name__ == "__main__":
    main()
