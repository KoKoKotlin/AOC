
# FILE="test.txt"
FILE="data.txt"

WIDTH = 0
HEIGHT = 0

def dbg(x):
    print(x)
    return x

def load_data():
    global WIDTH, HEIGHT
    lines = []
    with open(FILE, "r") as f:
        for line in f:
            lines.append(line.strip())

    WIDTH = len(lines[0])
    HEIGHT = len(lines)
    return lines

def test_rects(data, i, j):
    no_of_rects = 0

    for d in range(1, min(WIDTH - i, HEIGHT - j)):
        r1 = data[j][i]
        r2 = data[j + d][i]
        r3 = data[j][i + d]
        r4 = data[j + d][i + d]
        if r1 == r2 == r3 == r4 == "#":
            no_of_rects += 1

    return no_of_rects

def check_bounds(i, j):
    return 0 <= i < WIDTH and 0 <= j < HEIGHT

def test_rotated_rects(data, i, j):
    no_of_rects = 0
    for d in range(min(WIDTH, HEIGHT)):
        for a in range(d):
            d1, d2 = a, d - a
            coords = [(i,j), (i+d1,j+d2), (i-d2,j+d1), (i+d1-d2,j+d1+d2)]
            if not all(check_bounds(*c) for c in coords): continue
            r1, r2, r3, r4 = [data[y][x] for x,y in coords]
            if r1 == r2 == r3 == r4 == "#":
                no_of_rects += 1

    return no_of_rects

def solve_1(data):
    no_of_rects = 0
    for j in range(HEIGHT):
        for i in range(WIDTH):
            no_of_rects += test_rects(data, i, j)

    return no_of_rects

def solve_2(data):
    no_of_rects = 0
    for j in range(HEIGHT):
        for i in range(WIDTH):
            no_of_rects += test_rotated_rects(data, i, j)

    return no_of_rects

def main():
    data = load_data()
    print(f"Solution 1: {solve_1(data)}")
    print(f"Solution 1: {solve_2(data)}")

if __name__ == "__main__":
    main()
