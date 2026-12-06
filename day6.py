#made by alexis-dpt (https://github.com/alexis-dpt)
import sys
from collections import deque

ANCHORS = (1, 2, 3)
TARGETS = ((47, 30), (29, 59), (56, 35))
FLIPS = (
    lambda x, y: (x, y),
    lambda x, y: (-y, x),
    lambda x, y: (-x, -y),
    lambda x, y: (y, -x),
    lambda x, y: (x, -y),
    lambda x, y: (-x, y),
    lambda x, y: (y, x),
    lambda x, y: (-y, -x),
)

def read_input():
    path = sys.argv[1] if len(sys.argv) > 1 else input("Drop the input file here: ")
    with open(path.strip().strip('"')) as f:
        return f.read()

def choose_part():
    if len(sys.argv) > 2:
        return sys.argv[2].strip()
    return input("Which part (1 or 2)? ").strip()

def build_graph(text):
    graph = {}
    for line in text.split():
        start, rest = line.split("-")
        for end in rest.split(","):
            a, b = int(start), int(end)
            graph.setdefault(a, set()).add(b)
            graph.setdefault(b, set()).add(a)
    return graph

def distances(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist

def layout(graph):
    side = round(len(graph) ** 0.5)
    corners = sorted(n for n, links in graph.items() if len(links) == 2)
    from_corner = distances(graph, corners[0])
    beside = next(n for n in corners if from_corner[n] == side - 1)
    from_beside = distances(graph, beside)
    coords = {}
    for node in graph:
        x = (from_corner[node] - from_beside[node] + side - 1) // 2
        coords[node] = (x, from_corner[node] - x)
    return coords, side

def orient(coords):
    for flip in FLIPS:
        x, y = flip(*coords[ANCHORS[0]])
        dx, dy = TARGETS[0][0] - x, TARGETS[0][1] - y
        placed = [(flip(*coords[n])[0] + dx, flip(*coords[n])[1] + dy) for n in ANCHORS]
        if placed == list(TARGETS):
            return flip, dx, dy

coords, side = layout(build_graph(read_input()))
if choose_part() == "1":
    middle = (side - 1) // 2
    print(next(n for n, p in coords.items() if p == (middle, middle)))
else:
    flip, dx, dy = orient(coords)
    x, y = flip(*coords[2026])
    print(f"{x + dx},{y + dy}")
