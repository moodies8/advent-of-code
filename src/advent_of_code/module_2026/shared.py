import operator
from functools import reduce

def readfile_line_by_line(filename: str) -> any:
    with open(filename, encoding="utf-8") as f:
        for line in f:
            yield line.strip()    

def readfile(filename: str) -> str:
    filecontent = ""
    with open(filename, encoding="utf-8") as f:
        for line in f:
            filecontent += line.strip()    

    return filecontent



def sort_and_multiply_first_three(file_generator: any, reverse_sort: bool) -> int:
    working = {}
    for n in file_generator:
        index = working.get(n, 0)
        working[n]=(index+1)

    # sort working dict by value
    results = sorted(working.items(), key=lambda x: x[1], reverse=reverse_sort)
    print([x[0] for x in results[:3]])
    return reduce(operator.mul, [int(k[0]) for k in results[:3]])