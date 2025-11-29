Christmas Lights Kata – Python Implementation

This project is my solution to the “Christmas Lights Kata”.
The goal is to read a list of lighting instructions (turn on, turn off, toggle)
and apply them to a grid of 1000×1000 lights.

The program includes two parts:

Part 1: Lights are either ON (1) or OFF (0)

Part 2: Lights have a brightness value (0 or more)

All instructions are read from an external file called instructions.txt.

Project Files

christmas_lights.py — main Python program

instructions.txt — input instructions

README.md — project documentation

How to Run

Make sure Python 3.9+ is installed.

You can check with:

python --version

Run the program from the same folder:

python christmas_lights.py

The script will:

Read all instructions from instructions.txt

Apply them to the grid

Print the final results for Part 1 and Part 2

Example output:

Part 1 - number of lights on: 543210
Part 2 - total brightness: 17894532

Editing the Instructions

You can modify instructions.txt to test different commands.
Each line must follow one of these formats:

turn on X,Y through A,B
turn off X,Y through A,B
toggle X,Y through A,B

Example:

turn on 0,0 through 9,9
toggle 0,0 through 9,0
turn off 5,5 through 8,8

Testing with a Smaller Grid (Optional)

For easier debugging, you can temporarily change the grid size in the code:

solve_part1(instructions, size=10)

solve_part2(instructions, size=10)

This lets you test on a 10×10 grid instead of 1000×1000.

What I Learned

This kata helped me practice:

Parsing text instructions

Working with 2D grids

Using nested loops

Keeping a clean code structure

Separating logic from input (instructions file vs. Python code)

Author

Ahmad Abo-Alola
Python developer (in training)





