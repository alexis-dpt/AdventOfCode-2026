#made by alexis-dpt (https://github.com/alexis-dpt)
import sys

def read_input():
    path = sys.argv[1] if len(sys.argv) > 1 else input("Drop the input file here: ")
    with open(path.strip().strip('"')) as f:
        return [line.strip() for line in f if line.strip()]

def choose_part():
    if len(sys.argv) > 2:
        return sys.argv[2].strip()
    return input("Which part (1 or 2)? ").strip()

def trees_of(grid):
    return {(x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c == "#"}

def count_aligned(grid):
    trees = trees_of(grid)
    cols = {}
    for x, y in trees:
        cols.setdefault(x, []).append(y)
    total = 0
    for x, ys in cols.items():
        ys.sort()
        for i, y1 in enumerate(ys):
            for y2 in ys[i + 1:]:
                side = y2 - y1
                if (x + side, y1) in trees and (x + side, y2) in trees:
                    total += 1
    return total

def count_all(grid):
    trees = trees_of(grid)
    total = 0
    for ax, ay in trees:
        for bx, by in trees:
            dx, dy = bx - ax, by - ay
            if (dx or dy) and (ax - dy, ay + dx) in trees and (bx - dy, by + dx) in trees:
                total += 1
    return total // 4

grid = read_input()
print(count_aligned(grid) if choose_part() == "1" else count_all(grid))
