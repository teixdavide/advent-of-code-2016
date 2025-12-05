def read_input(filename):
    with open(filename, 'r') as file:
        line = file.readline().strip()
        print(f"Input line: {line}")
        return line.split(', ')


def calculate_distances(moves):
    x, y = 0, 0
    direction = 0
    visited = set()
    visited.add((x, y))
    first_revisit_distance = None

    directions = {
        0: (1, 0),
        90: (0, 1),
        180: (-1, 0),
        270: (0, -1)
    }

    for move in moves:
        turn, value = move[0], int(move[1:])
        if turn == 'R':
            direction = (direction - 90) % 360
        elif turn == 'L':
            direction = (direction + 90) % 360
        else:
            raise ValueError(f"Invalid turn: {turn}")

        dx, dy = directions[direction]

        for _ in range(value):
            x += dx
            y += dy
            if first_revisit_distance is None and (x, y) in visited:
                first_revisit_distance = abs(x) + abs(y)
            visited.add((x, y))

    part1_distance = abs(x) + abs(y)
    return part1_distance, first_revisit_distance


def main():
    moves = read_input('input.txt')
    part1, part2 = calculate_distances(moves)
    print(f"Part 1 - Final Manhattan distance: {part1}")
    if part2 is not None:
        print(f"Part 2 - First revisited location distance: {part2}")
    else:
        print("Part 2 - No location visited twice.")


if __name__ == "__main__":
    main()
