from .shared import readfile_line_by_line, sort_and_multiply_first_three

# DAY 1: part 1, sorted reverse and multiply more often find keys
def part1() -> int:
    return sort_and_multiply_first_three(readfile_line_by_line("src/advent_of_code/module_2026/input_day1.txt"), True)

# DAY 1: part 2, sorted and multiply less often find keys
def part2() -> int:
    return sort_and_multiply_first_three(readfile_line_by_line("src/advent_of_code/module_2026/input_day1.txt"), False)
