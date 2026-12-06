#made by alexis-dpt (https://github.com/alexis-dpt)
import sys
from collections import Counter

COLORS = "roygbv"

def read_input():
    path = sys.argv[1] if len(sys.argv) > 1 else input("Drop the input file here: ")
    with open(path.strip().strip('"')) as f:
        return f.read()

def choose_part():
    if len(sys.argv) > 2:
        return sys.argv[2].strip()
    return input("Which part (1 or 2)? ").strip()

def travel(program):
    pos = total = 0
    for letter in program:
        target = COLORS.index(letter)
        step = (target - pos) % 6 or 6
        total += step
        pos = target
    return total

def best_travel(program):
    left = Counter(program)
    pos = total = 0
    for _ in program:
        step, target = max(((t - pos) % 6 or 6, t) for t in range(6) if left[COLORS[t]])
        total += step
        pos = target
        left[COLORS[target]] -= 1
    return total

program = read_input().strip()
print(travel(program) if choose_part() == "1" else best_travel(program))
