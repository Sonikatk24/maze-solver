"""Finds the shortest maze path with breadth-first search."""
from collections import deque

def solve(m):
    start = next((r, c) for r, row in enumerate(m) for c, v in enumerate(row) if v == "S")
    queue, seen = deque([[start]]), {start}
    while queue:
        path = queue.popleft()
        r, c = path[-1]
        if m[r][c] == "E":
            return path
        for a, b in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
            if 0 <= a < len(m) and 0 <= b < len(m[0]) and m[a][b] != "#" and (a, b) not in seen:
                seen.add((a, b))
                queue.append(path + [(a, b)])
    return None


if __name__ == "__main__":
    m = ["S..#...", ".#.#.#.", ".#...#.", ".####..", "......E"]
    path = solve(m)
    for r, row in enumerate(m):
        print("".join("*" if (r, c) in path and v == "." else v for c, v in enumerate(row)))
    print("Steps:", len(path) - 1)
