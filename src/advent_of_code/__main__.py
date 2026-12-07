from .module_2026 import part1, part2, distance, distance_arranged
from .module_2026.shared import readfile


def day1():
    print("-" * 30 + "Day 1")
    print(part1())
    print(part2())

def day2():
    print("-" * 30 + "Day 2")
    wayroad = readfile("src/advent_of_code/module_2026/input_day2.txt")
    #distance("roygbv", wayroad)
    distance_arranged("roygbv", wayroad)




def main() -> None:
    print("Hello from advent-of-code!")
    day2()

if __name__ == "__main__":
    main()


