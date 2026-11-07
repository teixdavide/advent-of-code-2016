
import re

class MagneticStrip:
    def __init__(self, width, height):
        self.magnetic_strip = [['.'] * width for i in range(height)]

    def rotate_row(self, row_number, steps):
        row = self.magnetic_strip[row_number]
        steps %= len(row)

        last_x_elements = row[-steps:].copy() if steps else []

        for i in range(len(row) - steps - 1, -1, -1):
            self.magnetic_strip[row_number][i + steps] = row[i]

        for i in range(steps):
            self.magnetic_strip[row_number][i] = last_x_elements[i]

    def rotate_column(self, column_number, steps):
        last_x_elements = []
        height = len(self.magnetic_strip)

        for i in range(height - steps, height):
            last_x_elements.append(self.magnetic_strip[i][column_number])

        for i in range(height - steps - 1, -1, -1):
            self.magnetic_strip[i + steps][column_number] = self.magnetic_strip[i][column_number]

        for i in range(steps):
            self.magnetic_strip[i][column_number] = last_x_elements[i]

    def create_rectangle(self, width, height):
        for i in range(int(height)):
            for j in range(int(width)):
                self.magnetic_strip[i][j] = '#'

    def count_active(self):
        count = 0
        for i in range(len(self.magnetic_strip)):
            for j in range(len(self.magnetic_strip[0])):
                if self.magnetic_strip[i][j] == '#':
                    count += 1
        return count

    def __str__(self):
        return '\n'.join(''.join(row) for row in self.magnetic_strip)


def apply_step(magnetic_strip, line):
    if line[0:4] == 'rect':
        width, height = re.findall(r'rect\s+(\d+)x(\d+)', line)[0]
        magnetic_strip.create_rectangle(width, height)

    elif line[7:10] == "row":
        row_number, steps = re.findall(r'rotate row y=(\d+) by (\d+)', line)[0]
        magnetic_strip.rotate_row(int(row_number), int(steps))

    else:
        column_number, steps = re.findall(r'rotate column x=(\d+) by (\d+)', line)[0]
        magnetic_strip.rotate_column(int(column_number), int(steps))


def read_file(filename):
    magnetic_strip = MagneticStrip(50, 6)

    with open(filename) as file:
        for line in file:
            apply_step(magnetic_strip, line)

    print(magnetic_strip.count_active())
    print(magnetic_strip)

def main():
    filename = "input.txt"
    magnetic_strip = MagneticStrip(50, 6)

    with open(filename) as file:
        for line in file:
            apply_step(magnetic_strip, line)

    print(f"Number of active lights: {magnetic_strip.count_active()}")
    print(magnetic_strip)

if __name__ == '__main__':
    main()

