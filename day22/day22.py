from dataclasses import dataclass

@dataclass
class Node:
    x: int
    y: int
    size: int
    used: int


def all_possible_pairs (nodes : list[Node]):
    count = 0
    for i in range(len(nodes)):
        for j in range(len(nodes)):
            if (nodes[i].used == 0):
                continue
            if (i == j):
                continue
            if (nodes[i].used > (nodes[j].size - nodes[j].used)):
                continue
            count += 1
    return count

def read_nodes(filename: str) -> list[Node]:
    nodes = []

    with open(filename, "r") as file:
        for line in file:
            if not line.startswith("/dev/grid/node-"):
                continue

            parts = line.split()

            name = parts[0].split("/")[-1]
            coords = name.split("-")

            x = int(coords[1][1:])
            y = int(coords[2][1:])

            size = int(parts[1].removesuffix("T"))
            used = int(parts[2].removesuffix("T"))

            nodes.append(Node(x, y, size, used))

    return nodes

from collections import deque


def solve_part2(nodes: list[Node]) -> int:
    grid = {(node.x, node.y): node for node in nodes}

    empty = next(
        (node.x, node.y)
        for node in nodes
        if node.used == 0
    )

    goal = max(
        (node.x, node.y)
        for node in nodes
        if node.y == 0
    )

    target = (0, 0)

    min_size = min(node.size for node in nodes)

    walls = {
        (node.x, node.y)
        for node in nodes
        if node.used > min_size
    }

    queue = deque([(empty, goal, 0)])
    visited = {(empty, goal)}

    while queue:
        empty, goal, steps = queue.popleft()

        if goal == target:
            return steps

        x, y = empty

        for dx, dy in [
            (0, -1),
            (0, 1),
            (-1, 0),
            (1, 0),
        ]:
            source = (x + dx, y + dy)

            if source not in grid or source in walls:
                continue

            new_empty = source

            new_goal = empty if source == goal else goal

            state = (new_empty, new_goal)

            if state in visited:
                continue

            visited.add(state)
            queue.append((new_empty, new_goal, steps + 1))

    raise ValueError("No solution found")


def main():
    nodes = read_nodes("input.txt")

    print("Part 1:", all_possible_pairs(nodes))
    print("Part 2:", solve_part2(nodes))


if __name__ == "__main__":
    main()