from collections import deque
from itertools import combinations
from pathlib import Path
import re


FLOORS = {
    "first": 0,
    "second": 1,
    "third": 2,
    "fourth": 3,
}


def parse_input(text):
    components = {}
    seen_floors = set()

    for line in text.splitlines():
        match = re.fullmatch(
            r"The (first|second|third|fourth) floor contains (.+)\.",
            line.strip(),
        )
        if not match:
            continue

        floor = FLOORS[match.group(1)]
        if floor in seen_floors:
            raise ValueError(f"Floor {floor + 1} is described more than once")
        seen_floors.add(floor)

        description = match.group(2)
        if description == "nothing relevant":
            continue

        for element, kind in re.findall(
            r"([a-z]+)(-compatible microchip| generator)", description
        ):
            components.setdefault(element, {})[kind] = floor

    if seen_floors != set(range(4)):
        raise ValueError("Input must describe all four floors")
    if not components:
        raise ValueError("Input does not contain any components")
    for element, parts in components.items():
        if set(parts) != {" generator", "-compatible microchip"}:
            raise ValueError(f"Incomplete component pair for {element}")

    return tuple(sorted(
        (parts[" generator"], parts["-compatible microchip"])
        for parts in components.values()
    ))


def is_safe(pairs):
    generators_by_floor = {
        generator_floor for generator_floor, _ in pairs
    }

    for generator_floor, chip_floor in pairs:
        if (
            chip_floor in generators_by_floor
            and generator_floor != chip_floor
        ):
            return False
    return True


def minimum_steps(initial_pairs):
    if not is_safe(initial_pairs):
        raise ValueError("Initial floor arrangement is unsafe")

    initial_state = (0, tuple(sorted(initial_pairs)))
    queue = deque([(initial_state, 0)])
    visited = {initial_state}
    top_floor = 3

    while queue:
        (elevator, pairs), steps = queue.popleft()
        if all(generator == top_floor and chip == top_floor
               for generator, chip in pairs):
            return steps

        items = [
            (pair_index, component_index)
            for pair_index, pair in enumerate(pairs)
            for component_index, floor in enumerate(pair)
            if floor == elevator
        ]
        cargo_options = (
            list(combinations(items, 2))
            + [(item,) for item in items]
        )

        destinations = []
        if elevator < top_floor:
            destinations.append(elevator + 1)
        if elevator > 0 and any(
            floor < elevator for pair in pairs for floor in pair
        ):
            destinations.append(elevator - 1)

        for destination in destinations:
            for cargo in cargo_options:
                next_pairs = [list(pair) for pair in pairs]
                for pair_index, component_index in cargo:
                    next_pairs[pair_index][component_index] = destination

                canonical_pairs = tuple(sorted(
                    (generator, chip) for generator, chip in next_pairs
                ))
                if not is_safe(canonical_pairs):
                    continue

                next_state = (destination, canonical_pairs)
                if next_state not in visited:
                    visited.add(next_state)
                    queue.append((next_state, steps + 1))

    raise ValueError("No safe sequence of elevator moves reaches the fourth floor")


def solve(text):
    pairs = parse_input(text)
    part_1 = minimum_steps(pairs)
    part_2 = minimum_steps(pairs + ((0, 0), (0, 0)))
    return part_1, part_2


def main():
    input_path = Path(__file__).with_name("input.txt")
    with input_path.open() as file:
        part_1, part_2 = solve(file.read())

    print(f"Part 1: {part_1}")
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    main()
