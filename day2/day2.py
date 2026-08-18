KEYBOARD_1 = [
    ['1', '2', '3'],
    ['4', '5', '6'],
    ['7', '8', '9']
]

KEYBOARD_2 = [
    [None, None, '1', None, None],
    [None, '2', '3', '4', None],
    ['5', '6', '7', '8', '9'],
    [None, 'A', 'B', 'C', None],
    [None, None, 'D', None, None]
]

def next_button(current_button, direction, keyboard):
    x, y = current_button
    if direction == 'U':
        x = max(0, x - 1)
        if keyboard[x][y] is None:
            x += 1
    elif direction == 'D':
        x = min(len(keyboard) - 1, x + 1)
        if keyboard[x][y] is None:
            x -= 1
    elif direction == 'L':
        y = max(0, y - 1)
        if keyboard[x][y] is None:
            y += 1
    elif direction == 'R':
        y = min(len(keyboard[0]) - 1, y + 1)
        if keyboard[x][y] is None:
            y -= 1
    return (x, y)

def solve(filename, keyboard, first_button):
    code = ''
    current_button = first_button
    with open(filename) as file:
        for line in file:
            for direction in line:
                current_button = next_button(current_button, direction, keyboard)
            code += keyboard[current_button[0]][current_button[1]]
    return code

def main():
    print(f"First part: {solve('input.txt', keyboard=KEYBOARD_1, first_button=(1,1))}")
    print(f"Second part: {solve('input.txt', keyboard=KEYBOARD_2, first_button=(2,0))}")

if __name__ == '__main__':
    main()