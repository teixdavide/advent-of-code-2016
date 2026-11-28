import hashlib
from collections import deque

class Position:
    def __init__(self, x, y, path = ""):
        self.x = x
        self.y = y
        self.path = path

    def __eq__(self, value):
        return self.x == value.x and self.y == value.y

class Maze:
    def __init__(self, width : int, height : int, passcode : str):
        self.width = width
        self.height = height
        self.passcode = passcode

    def next_possible_moves(self, pos: Position):
        md5_hash = hashlib.md5(
            (self.passcode + pos.path).encode()
        ).hexdigest()

        up, down, left, right = md5_hash[0:4]

        possible_moves = []

        # Up
        if up in "bcdef" and pos.y > 0:
            possible_moves.append(
                Position(pos.x, pos.y - 1, pos.path + "U")
            )

        # Down
        if down in "bcdef" and pos.y < self.height - 1:
            possible_moves.append(
                Position(pos.x, pos.y + 1, pos.path + "D")
            )

        # Left
        if left in "bcdef" and pos.x > 0:
            possible_moves.append(
                Position(pos.x - 1, pos.y, pos.path + "L")
            )

        # Right
        if right in "bcdef" and pos.x < self.width - 1:
            possible_moves.append(
                Position(pos.x + 1, pos.y, pos.path + "R")
            )

        return possible_moves



def solve_part1(maze : Maze, initial_position : Position):
    queue = deque()
    current_position = initial_position

    while(current_position != Position(maze.width-1, maze.height-1)):
        next_moves = maze.next_possible_moves(current_position)
        for move in next_moves:
            queue.append(move)

        current_position = queue.popleft()
    return current_position

def solve_part2(maze : Maze, initial_position : Position):
    queue = deque()
    queue.append(initial_position)
    max_steps = 0

    while queue:
        current_position = queue.popleft()
        if current_position.x == maze.width - 1 and \
           current_position.y == maze.height - 1:

            max_steps = max(max_steps, len(current_position.path))
            continue
        next_moves = maze.next_possible_moves(current_position)
        for move in next_moves:
            queue.append(move)

    return max_steps



def main():
    PASSCODE = "gdjjyniy"
    WIDTH, HEIGHT = 4, 4

    maze = Maze(WIDTH, HEIGHT, PASSCODE)
    initial_position = Position(0, 0)

    res1 = solve_part1(maze, initial_position)
    res2 = solve_part2(maze, initial_position)
    print(f"Part 1 (Shortest path): {res1.path}")
    print(f"Part 2 (Longest path):  {res2}")

if __name__ == '__main__':
    main()