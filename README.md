# Advent of Code 2026 - Python Solutions

Python solutions for [Advent of Code 2026](https://adventofcode.com/2026), one script per day, standard library only.

This is a small personal repository for working through the Advent of Code 2026 puzzles in Python. Each script follows the puzzle statement closely: the input format is parsed directly from the file, the algorithm is kept as simple as the problem allows, and both parts of the day share the same parsing code. Typical techniques are breadth-first search, hashing, sorting and counting, and bitmasks where they make a loop fast enough. There is no framework, no shared utility module, and no dependency to install, so a script can be copied out and run on its own.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Usage

Each script handles both parts of its day and reads the puzzle input from a file.

Drag and drop the input file onto the script, then pick a part when prompted:

```
Which part (1 or 2)?
```

Or pass the file and the part directly:

```bash
python day.py input.txt 1
python day.py input.txt 2
```

Every script prints a single line: the answer for the selected part.

## Structure

```
day1.py    Day 1 - Dusty Shed
day2.py    Day 2 - Fulminating Farmland
day3.py    Day 3 - Foggy Forest
day4.py    Day 4 - Perilous Pier
day5.py    Day 5 - Rhythmic Factory
day6.py    Day 6 - Obscured Airfield
```

## Notes

- Puzzle inputs are not included in this repository.
- Scripts are written to stay close to the problem statement rather than to be generic.
- Every solution is checked against the examples given in the puzzle text.

## Author

[alexis-dpt](https://github.com/alexis-dpt)
