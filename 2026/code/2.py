DAY = 2
YEAR = 2026

START = f'/workspaces/Advent of Code/{YEAR}'
SAMPLE_PATH_A = f'{START}/sample/{DAY}A.txt'
SAMPLE_PATH_B = f'{START}/sample/{DAY}B.txt'
SAMPLE_PATH_C = f'{START}/sample/{DAY}C.txt'
SAMPLE_PATH_D = f'{START}/sample/{DAY}D.txt'
SAMPLE_PATH_E = f'{START}/sample/{DAY}E.txt'
SAMPLE_PATH_F = f'{START}/sample/{DAY}F.txt'
SAMPLE_PATH_G = f'{START}/sample/{DAY}G.txt'
SAMPLE_PATH_H = f'{START}/sample/{DAY}H.txt'
DATA_PATH = f'{START}/data/{DAY}.txt'

ONLY_ARGS = []
ONLY_SAMPLE = [SAMPLE_PATH_A, SAMPLE_PATH_B, SAMPLE_PATH_C, SAMPLE_PATH_D, SAMPLE_PATH_E, SAMPLE_PATH_F, SAMPLE_PATH_G, SAMPLE_PATH_H]
ONLY_DATA = [DATA_PATH]
ALL = [SAMPLE_PATH_A, SAMPLE_PATH_B, SAMPLE_PATH_C, SAMPLE_PATH_D, SAMPLE_PATH_E, SAMPLE_PATH_F, SAMPLE_PATH_G, SAMPLE_PATH_H, DATA_PATH]

RUN = ONLY_SAMPLE

# --------------------------------

import pathlib
import sys

SAMPLE_ANSWER_1 = 16,11,30,35
SAMPLE_ANSWER_2 = None

def parse(puzzle_input):
    # parse the input
    return [line for line in puzzle_input]

def travel(s,e):
    next_waypoint = {'r':'o','o':'y','y':'g','g':'b','b':'v','v':'r'}
    curr = next_waypoint.get(s)
    count =1
    while curr != e:
        curr = next_waypoint.get(curr)
        count += 1
    return count

def hard_coded_dist_dict():
    ret = {}
    colors = ['r','o','y','g','b','v']
    for c1 in colors:
        for c2 in colors:
            ret.update({(c1,c2):travel(c1,c2)})
    print(ret)

dist_dict = {('r', 'r'): 6, ('r', 'o'): 1, 
            ('r', 'y'): 2, ('r', 'g'): 3, 
            ('r', 'b'): 4, ('r', 'v'): 5, 
            ('o', 'r'): 5, ('o', 'o'): 6, 
            ('o', 'y'): 1, ('o', 'g'): 2, 
            ('o', 'b'): 3, ('o', 'v'): 4, 
            ('y', 'r'): 4, ('y', 'o'): 5, 
            ('y', 'y'): 6, ('y', 'g'): 1, 
            ('y', 'b'): 2, ('y', 'v'): 3, 
            ('g', 'r'): 3, ('g', 'o'): 4, 
            ('g', 'y'): 5, ('g', 'g'): 6, 
            ('g', 'b'): 1, ('g', 'v'): 2, 
            ('b', 'r'): 2, ('b', 'o'): 3, 
            ('b', 'y'): 4, ('b', 'g'): 5, 
            ('b', 'b'): 6, ('b', 'v'): 1, 
            ('v', 'r'): 1, ('v', 'o'): 2, 
            ('v', 'y'): 3, ('v', 'g'): 4, 
            ('v', 'b'): 5, ('v', 'v'): 6}

def part1(parsed):
    start = 'r'
    count = 0
    for waypoint in parsed:
        count += dist_dict[(start,waypoint)]
        start = waypoint
    return count

def part2(parsed):
    rem_instruct = parsed
    count = 0
    start = 'r'
    while len(rem_instruct) > 0:
        max_next = rem_instruct[0]
        for i in range(len(rem_instruct)):
            if dist_dict[(start,rem_instruct[i])] > dist_dict[(start,max_next)]:
                max_next = rem_instruct[i]
#        print(max_next)
        rem_instruct.remove(max_next)
        count += dist_dict[(start,max_next)]
        start = max_next
    return count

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