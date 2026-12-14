DAY = 1
YEAR = 2026

START = f'/workspaces/Advent of Code/{YEAR}'
SAMPLE_PATH = f'{START}/sample/{DAY}.txt'
DATA_PATH = f'{START}/data/{DAY}.txt'

ONLY_ARGS = []
ONLY_SAMPLE = [SAMPLE_PATH]
ONLY_DATA = [DATA_PATH]
ALL = [SAMPLE_PATH, DATA_PATH]

RUN = ONLY_DATA

# --------------------------------

import pathlib
import sys

SAMPLE_ANSWER_1 = 186276
SAMPLE_ANSWER_2 = 193050

def parse(puzzle_input):
    # parse the input
    count = {}
    for l in puzzle_input.split():
        line = int(l)
        if line in count:
            count[line] += 1
        else:
            count[line] = 1
    return count

def mul_first_3_keys_in_dict(d):
    ret = 1
    c = 0
    for k in d.keys():
        ret = ret * k
        c += 1
        if c == 3: break
    return ret

def part1(parsed):
    count = dict(sorted(parsed.items(), key=lambda item: (item[1], item[0]),reverse=True))
    return mul_first_3_keys_in_dict(count)

def part2(parsed):
    count = dict(sorted(parsed.items(), key=lambda item: (item[1], item[0])))
    return mul_first_3_keys_in_dict(count)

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