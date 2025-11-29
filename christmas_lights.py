# christmas_lights.py
# Christmas Lights Kata - Python Implementation (Part 1 & Part 2)

# ---------------------------------------------------------
# Read instructions from a text file
# ---------------------------------------------------------
def read_instructions(path="instructions.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


# ---------------------------------------------------------
# Parse one instruction line into components
# ---------------------------------------------------------
def parse_instruction(line):
    parts = line.split()

    if parts[0] == "toggle":
        command = "toggle"
        start = parts[1]
        end = parts[3]
    else:
        command = parts[0] + " " + parts[1]   # "turn on" or "turn off"
        start = parts[2]
        end = parts[4]

    start_x, start_y = map(int, start.split(","))
    end_x, end_y = map(int, end.split(","))

    return command, start_x, start_y, end_x, end_y


# ---------------------------------------------------------
# Part 1: binary light grid (0 = off, 1 = on)
# ---------------------------------------------------------
def solve_part1(instructions, size=1000):
    grid = [[0] * size for _ in range(size)]

    for line in instructions:
        command, start_x, start_y, end_x, end_y = parse_instruction(line)

        for x in range(start_x, end_x + 1):
            for y in range(start_y, end_y + 1):
                if command == "turn on":
                    grid[x][y] = 1
                elif command == "turn off":
                    grid[x][y] = 0
                elif command == "toggle":
                    grid[x][y] = 1 - grid[x][y]

    total_on = 0
    for row in grid:
        for value in row:
            total_on += value

    return total_on


# ---------------------------------------------------------
# Part 2: brightness grid (integer values >= 0)
# ---------------------------------------------------------
def solve_part2(instructions, size=1000):
    grid = [[0] * size for _ in range(size)]

    for line in instructions:
        command, start_x, start_y, end_x, end_y = parse_instruction(line)

        for x in range(start_x, end_x + 1):
            for y in range(start_y, end_y + 1):
                if command == "turn on":
                    grid[x][y] += 1
                elif command == "turn off":
                    if grid[x][y] > 0:
                        grid[x][y] -= 1
                elif command == "toggle":
                    grid[x][y] += 2

    total_brightness = 0
    for row in grid:
        for value in row:
            total_brightness += value

    return total_brightness


# ---------------------------------------------------------
# Main program
# ---------------------------------------------------------
def main():
    instructions = read_instructions("instructions.txt")

    part1_result = solve_part1(instructions, size=1000)
    print("Part 1 - number of lights on:", part1_result)

    part2_result = solve_part2(instructions, size=1000)
    print("Part 2 - total brightness:", part2_result)


if __name__ == "__main__":
    main()
