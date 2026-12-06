#made by alexis-dpt (https://github.com/alexis-dpt)
import sys

def read_input():
    path = sys.argv[1] if len(sys.argv) > 1 else input("Drop the input file here: ")
    with open(path.strip().strip('"')) as f:
        return f.read()

def choose_part():
    if len(sys.argv) > 2:
        return sys.argv[2].strip()
    return input("Which part (1 or 2)? ").strip()

def min_period(barcode):
    n = len(barcode)
    known = 0
    masks = {c: 0 for c in "roygbv"}
    for i, letter in enumerate(barcode):
        if letter != "?":
            known |= 1 << i
            masks[letter] |= 1 << i
    others = {c: known & ~m for c, m in masks.items()}
    for period in range(1, n + 1):
        for gap in range(period, n, period):
            if any((m << gap) & others[c] for c, m in masks.items()):
                break
        else:
            return period
    return n

text = read_input()
if choose_part() == "1":
    print(sum(min_period(line) for line in text.split()))
else:
    print(min_period("".join(text.split())))
