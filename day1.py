#made by alexis-dpt (https://github.com/alexis-dpt)
import sys
from collections import Counter

def read_input():
    path = sys.argv[1] if len(sys.argv) > 1 else input("Drop the input file here: ")
    with open(path.strip().strip('"')) as f:
        return f.read()

def choose_part():
    if len(sys.argv) > 2:
        return sys.argv[2].strip()
    return input("Which part (1 or 2)? ").strip()

def part_one(text):
    counts = Counter(int(v) for v in text.split())
    top = counts.most_common(3)
    return top[0][0] * top[1][0] * top[2][0]

def part_two(text):
    counts = Counter(int(v) for v in text.split())
    rarest = sorted(counts.items(), key=lambda kv: (kv[1], kv[0]))[:3]
    return rarest[0][0] * rarest[1][0] * rarest[2][0]

text = read_input()
print(part_one(text) if choose_part() == "1" else part_two(text))
