from collections import deque

def magic_function(x, y, fav_number):
    return x*x + 3*x + 2*x*y + y + y*y + fav_number

def is_open_space(x, y, fav_number):
    magic_number = magic_function(x, y, fav_number)
    count = 0
    while magic_number > 0:
        count += magic_number % 2
        magic_number = magic_number // 2
    return count % 2 == 0

def list_next_positions(x, y):
    return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

def distance_to_goal(ini_x, ini_y, goal_x, goal_y, fav_number):
    queue = deque()
    queue.append((ini_x, ini_y, 0))

    visited = set()

    while queue:
        x, y, dist = queue.popleft()
        visited.add((x, y))

        if (x, y) == (goal_x, goal_y):
            return dist

        next_positions = list_next_positions(x, y)

        for nx, ny in next_positions:
            if (nx, ny) not in visited and nx >= 0 and ny >= 0:
                if is_open_space(nx, ny, fav_number):
                    queue.append((nx, ny, dist + 1))

    return -1


def maximum_reached(ini_x, ini_y, max_distance, fav_number):
    queue = deque()
    queue.append((ini_x, ini_y, 0))

    visited = set()

    while queue:
        x, y, dist = queue.popleft()
        if (dist > max_distance):
            continue

        visited.add((x, y))
        next_positions = list_next_positions(x, y)

        for nx, ny in next_positions:
            if (nx, ny) not in visited and nx >= 0 and ny >= 0:
                if is_open_space(nx, ny, fav_number):
                    queue.append((nx, ny, dist + 1))

    return len(visited)


def main():
    INI_X, INI_Y = 1, 1
    GOAL_X, GOAL_Y = 31, 39
    FAV_NUMBER = 1350
    MAX_DIST = 50

    distance = distance_to_goal(
        INI_X, INI_Y, GOAL_X, GOAL_Y, FAV_NUMBER
    )

    reachable = maximum_reached(
        INI_X, INI_Y, MAX_DIST, FAV_NUMBER
    )

    print(f"Part 1 - Shortest distance to goal: {distance}")
    print(f"Part 2 - Locations reachable within {MAX_DIST} steps: {reachable}")


if __name__ == "__main__":
    main()