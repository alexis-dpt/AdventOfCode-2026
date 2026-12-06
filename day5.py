#made by alexis-dpt (https://github.com/alexis-dpt)
import re
import sys

def read_input():
    path = sys.argv[1] if len(sys.argv) > 1 else input("Drop the input file here: ")
    with open(path.strip().strip('"')) as f:
        return re.findall(r"\[(.*?)\]", f.read())

def choose_part():
    if len(sys.argv) > 2:
        return sys.argv[2].strip()
    return input("Which part (1 or 2)? ").strip()

def press(value, button):
    if button == "oct":
        return int(format(value, "o"))
    if button == "bksp":
        return value // 10
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    return int(button) if value == 0 else int(str(value) + button)

def part_one(buttons):
    seen = reached = {0}
    for _ in range(3):
        reached = {press(v, b) for v in reached for b in buttons}
        seen |= reached
    return sum(seen)

def part_two(buttons):
    seen = {0}
    edge = [0]
    while edge:
        nxt = []
        for v in edge:
            for b in buttons:
                w = press(v, b)
                if w <= 9999 and w not in seen:
                    seen.add(w)
                    nxt.append(w)
        edge = nxt
    return sum(seen)

buttons = read_input()
print(part_one(buttons) if choose_part() == "1" else part_two(buttons))
