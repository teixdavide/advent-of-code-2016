def valid_triangle(a, b, c):
    return a + b > c and a + c > b and b + c > a

def solve_horizontal(filename):
    valid_triangles_count = 0
    with open(filename) as file:
        for line in file:
            sides = line.strip().split(" ")
            sides = [side for side in sides if side != ""]
            valid_triangles_count += valid_triangle(int(sides[0]), int(sides[1]), int(sides[2]))
    return valid_triangles_count

def solve_vertical(filename):
    valid_triangles_count = 0
    with open(filename) as file:
        lines = file.readlines()
        for i in range(0, len(lines), 3):
            sides1 = [int(side) for side in lines[i].strip().split(" ") if side != ""]
            sides2 = [int(side) for side in lines[i + 1].strip().split(" ") if side != ""]
            sides3 = [int(side) for side in lines[i + 2].strip().split(" ") if side != ""]
            valid_triangles_count += valid_triangle(sides1[0], sides2[0], sides3[0])
            valid_triangles_count += valid_triangle(sides1[1], sides2[1], sides3[1])
            valid_triangles_count += valid_triangle(sides1[2], sides2[2], sides3[2])
    return valid_triangles_count

def main():
    print(f"First part: {solve_horizontal('input.txt')}")
    print(f"Second part: {solve_vertical('input.txt')}")

if __name__ == '__main__':
    main()