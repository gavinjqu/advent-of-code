'''
The path is repeating pattern of six colors: 
red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...

Starting at a red waypoint, what distance would the program cause the robot to travel?
'''
from collections import Counter

def load_waypoints(path):
    with open(path) as f:
        # loops through each line delimited by white space
        raw_input = list(f.read().strip())
        return raw_input

def convert(raw_input):
    mapping = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }
    return [mapping.get(item) for item in raw_input]

# modular arithmetic of 6
def count_path(converted_waypoints):
    dist = 0
    total = 0
    current_pos = 0

    for target in converted_waypoints:
        if (target - current_pos) != 0:
            dist = (target - current_pos) % 6 
            total += dist
            current_pos = target
        else: 
            total += 6

    return total

'''
Use the Elves' trick to rearrange the instructions in the program. 
count the number of max moves until it runs out then use the next max move
Starting at a red waypoint, 
what distance would the rearranged program cause the robot to travel?
'''

def distance(current, target):
    if (target - current) != 0:
        return (target - current) % 6
    else:
        return 6

# use greedy approach
def extend_path(converted_waypoints):
    counts = Counter(converted_waypoints)
    current = 0
    total = 0

    for _ in range(len(converted_waypoints)):
        candidates = [c for c in counts if counts[c] > 0] # gives key
        # find color with highest score
        best = max(candidates, key=lambda c: distance(current, c)) # key picks item with highest score
        total += distance(current, best)
        counts[best] -= 1
        current = best

    return total

raw_input = load_waypoints("input02.txt")
converted_waypoints = convert(raw_input)
print(f"longest distance before rearranging: {count_path(converted_waypoints)}")
print(f"longest distance after rearranging: {extend_path(converted_waypoints)}")