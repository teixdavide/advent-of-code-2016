class Condition:
    def __init__(self, lower_bound, upper_bound):
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound

    def inside_bound(self, number : int):
        return number >= self.lower_bound and number <= self.upper_bound


def solve(conditions: list[Condition]):
    conditions.sort(key=lambda c: c.lower_bound)
    current = 0
    count = 0

    for condition in conditions:
        if condition.lower_bound > current:
            return current

        current = max(current, condition.upper_bound + 1)

    return current

def solve_part2(conditions: list[Condition]):
    conditions.sort(key=lambda c: c.lower_bound)

    current = 0
    count_allowed = 0
    max_ip = 4294967295

    for condition in conditions:
        if condition.lower_bound > current:
            count_allowed += condition.lower_bound - current

        current = max(current, condition.upper_bound + 1)

    if current <= max_ip:
        count_allowed += max_ip - current + 1

    return count_allowed

def main():
    conditions = []

    with open("input.txt", "r") as file:
        for line in file:
            lower, upper = map(int, line.strip().split("-"))
            conditions.append(Condition(lower, upper))

    print(f"Part 1 (lowest allowed IP): {solve(conditions)}")
    print(f"Part 2 (total allowed IPs): {solve_part2(conditions)}")


if __name__ == "__main__":
    main()