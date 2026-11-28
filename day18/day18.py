def next_char(left, center, right):
    if (left, center, right) in [
        ('^', '^', '.'),
        ('.', '^', '^'),
        ('^', '.', '.'),
        ('.', '.', '^')
    ]:
        return '^'

    return '.'


def solve(initial_state: str, n_times):
    count_traps = initial_state.count('.')

    for _ in range(n_times - 1):
        processed_state = '.' + initial_state + '.'
        new_state = ""

        for i in range(1, len(processed_state) - 1):
            new_state += next_char(
                processed_state[i-1],
                processed_state[i],
                processed_state[i+1]
            )

        initial_state = new_state
        count_traps += new_state.count('.')

    return count_traps

def main():
    N_TIMES_1 = 40
    N_TIMES_2 = 400000
    with open("input.txt", "r") as file:
        initial_state = file.read().strip()

    print(f"Part 1 ({N_TIMES_1} rows): {solve(initial_state, N_TIMES_1)}")
    print(f"Part 2 ({N_TIMES_2} rows): {solve(initial_state, N_TIMES_2)}")

if __name__ == '__main__':
    main()
