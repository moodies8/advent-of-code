from .shared import readfile
from functools import cmp_to_key


# Day 1

# relative distance
def get_distance(pattern: str, start: str, end: str) -> int:
    distance = pattern.index(end) - pattern.index(start)
    if distance == 0:
        return len(pattern)
    if distance < 0:
        return len(pattern) - abs(distance)

    #print("Comparing {} - {}, resulting distance {}".format(start, end, distance))
    return distance

# verify distance 
def test():
    pattern = "roygbv"
    tests = [
        ("r", "o", 1), 
        ("r", "y", 2), 
        ("r", "g", 3), 
        ("r", "v", 5), 
        ("g", "y", 5),
        ("o", "g", 2),
        ("g", "o", 4),
        ("g", "r", 3),
        ("v", "r", 1),
        ("v", "o", 2),
    ]
    for test in tests: 
        assert get_distance(pattern, test[0], test[1]) == test[2], "distance({}, {}) != {}".format(test[0], test[1], test[2])

# sum of distances
def distance(pattern: str, wayroad: str):
    distance = 0
    current_position = pattern[0]
    for waypoint in wayroad:
        rel_distance = get_distance(pattern, current_position, waypoint)
        distance += rel_distance
        print("{} -> {} = {} | TOT: {}".format(current_position, waypoint, rel_distance, distance))
        current_position = waypoint
    return distance


# Day 2 - part 3
# rearrange the sequence to make first further distances

def distance_arranged(pattern: str, wayroad: str):
    

    return distance(pattern, rearrange(pattern, wayroad))

def rearrange(pattern: str, wayroad: str):
    wayroad_arranged = sorted(
       wayroad, 
       key=lambda waypoint: get_distance(pattern, pattern[0],waypoint), 
       reverse=True
   )

    print("Pattern: " + pattern)
    print()
    print("Wayroad original: " + wayroad)
    print()    
    print("Wayroad arranged: " + "".join(wayroad_arranged))

    
    return "".join(wayroad_arranged)