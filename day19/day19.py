

def solve_part1(n_elves: int):
    power = 1

    while power * 2 <= n_elves:
        power *= 2

    return 2 * (n_elves - power) + 1

def solve_part2(n_elves: int):
    power = 1

    while power * 3 <= n_elves:
        power *= 3

    if n_elves == power:
        return n_elves
    elif n_elves <= 2 * power:
        return n_elves - power
    else:
        return 2 * n_elves - 3 * power


def main():
    N_ELVES = 3014387

    print(f"Part 1 (next elf): {solve_part1(N_ELVES)}")
    print(f"Part 2 (opposite elf): {solve_part2(N_ELVES)}")


if __name__ == '__main__':
    main()