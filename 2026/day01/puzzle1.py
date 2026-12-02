'''
Day 1 - past 1
Analyze your list of IDs from input.txt
What do you get if you multiply together the three IDs which appear most often?
'''

from collections import Counter
from math import prod

def load_ids(path):
    with open(path) as f:
        # loops through each line delimited by white space
        return [int(line) for line in f.read().split()]

def top_three(ids):
    product = 1
    for item, count in Counter(ids).most_common(3):
        product *= item

    return product


'''
Past 2 - 
Analyze your list of IDs again. 
What do you get if you multiply together the three IDs which appear least often?
'''

def bottom_three(ids):
    product_least = 1
    for item, count in Counter(ids).most_common()[-3:]:
        product_least *= item
    return product_least


ids = load_ids("input.txt")
print(top_three(ids))
print(f"Product of top three is {top_three(ids)}")
print(f"Least common top 3 product is {bottom_three(ids)}")
