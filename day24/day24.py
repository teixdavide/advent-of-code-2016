
from collections import deque


class Maze:

    def __init__(self, input_file, n_checkpoints):
        self.n_checkpoints = n_checkpoints

        with open(input_file, "r") as file:
            self.maze = file.read().strip().splitlines()

    def find_checkpoint(self, checkpoint):
        checkpoint = str(checkpoint)

        for y, line in enumerate(self.maze):
            if checkpoint in line:
                x = line.find(checkpoint)
                return (x, y)

        return None

    def calculate_distance(self, start, end):
        # Coordinates
        x_start, y_start = self.find_checkpoint(start)

        # BFS
        queue = deque()
        queue.append((x_start, y_start, 0))

        visited = {(x_start, y_start)}

        while queue:
            house_x, house_y, dist = queue.popleft()

            if self.maze[house_y][house_x] == str(end):
                return dist

            next_houses = [
                (house_x + 1, house_y, dist + 1),
                (house_x - 1, house_y, dist + 1),
                (house_x, house_y + 1, dist + 1),
                (house_x, house_y - 1, dist + 1)
            ]

            for h in next_houses:
                x, y, new_dist = h

                if (0 <= y < len(self.maze)
                    and 0 <= x < len(self.maze[y])
                    and self.maze[y][x] != '#'
                    and (x, y) not in visited):

                    visited.add((x, y))
                    queue.append(h)

        return -1


def generate_graph(input_file: str, n_checkpoints):
    maze = Maze(input_file, n_checkpoints)

    for i in range(0, maze.n_checkpoints):
        for j in range(i + 1, maze.n_checkpoints + 1):
            print(maze.calculate_distance(i, j))



def generate_graph(input_file : str, n_checkpoints):
    maze = Maze(input_file, n_checkpoints)

    graph = [
        [0] * (n_checkpoints + 1)
        for _ in range(n_checkpoints + 1)
    ]

    for i in range(0, maze.n_checkpoints):
        for j in range(i+1, maze.n_checkpoints + 1):
            dist = maze.calculate_distance(i, j)
            graph[i][j] = dist
            graph[j][i] = dist
    return graph

def tsp(graph, start, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)

    if len(visited) == len(graph):
        visited.remove(start)
        return 0, graph[start][0]

    min_path = float('inf')
    min_cycle = float('inf')

    for i in range(len(graph)):
        if i not in visited:
            path, cycle = tsp(graph, i, visited)

            path += graph[start][i]
            cycle += graph[start][i]

            min_path = min(min_path, path)
            min_cycle = min(min_cycle, cycle)

    visited.remove(start)

    return min_path, min_cycle

def main():
    graph = generate_graph("input.txt", 7)

    part1, part2 = tsp(graph, 0)

    print("Part 1 - Minimum distance visiting all nodes once:", part1)
    print("Part 2 - Minimum distance visiting all nodes and returning to start:", part2)


if __name__ == '__main__':
    main()
