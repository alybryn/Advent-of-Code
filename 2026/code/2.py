DAY = 2
YEAR = 2026

START = f'/workspaces/Advent of Code/{YEAR}'
SAMPLE_PATH_A = f'{START}/sample/{DAY}A.txt'
SAMPLE_PATH_B = f'{START}/sample/{DAY}B.txt'
SAMPLE_PATH_C = f'{START}/sample/{DAY}C.txt'
SAMPLE_PATH_D = f'{START}/sample/{DAY}D.txt'
DATA_PATH = f'{START}/data/{DAY}.txt'

ONLY_ARGS = []
ONLY_SAMPLE = [SAMPLE_PATH_A,SAMPLE_PATH_B,SAMPLE_PATH_C,SAMPLE_PATH_D]
ONLY_DATA = [DATA_PATH]
ALL = [SAMPLE_PATH_A,SAMPLE_PATH_B,SAMPLE_PATH_C,SAMPLE_PATH_D, DATA_PATH]

RUN = ONLY_SAMPLE

# --------------------------------

import pathlib
import sys

SAMPLE_ANSWER_1 = 16,11,30,35
SAMPLE_ANSWER_2 = None

def parse(puzzle_input):
    # parse the input
    return [line for line in puzzle_input]

next_waypoint = {'r':'o','o':'y','y':'g','g':'b','b':'v','v':'r'}

def travel(s,e):
    curr = next_waypoint.get(s)
    count =1
    while curr != e:
        curr = next_waypoint.get(curr)
        count += 1
    return count

def part1(parsed):
    start = 'r'
    count = 0
    for waypoint in parsed:
        count += travel(start,waypoint)
        start = waypoint
    return count

def part2(parsed):
    return 0

def solve(puzzle_input):
    data = parse(puzzle_input)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2

def run(path):
    print(f'{path}')
    puzzle_input = pathlib.Path(path).read_text().strip()

    solutions = solve(puzzle_input)
    print('\n'.join(str(solution) for solution in solutions))

if __name__ == "__main__":
    for path in RUN:
        run(path)
    for path in sys.argv[1:]:
        run(path)