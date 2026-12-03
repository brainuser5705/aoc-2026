# with open("data/day2.txt") as file:
#     first_line = file.readline().rstrip("\n")

#     total = 0
#     curr_letter = 'r'

#     mapping = {"r" : 1, "o" : 2, "y" : 3, "g" : 4, "b" : 5, "v" : 6}

#     for tgt_letter in first_line:
#         if curr_letter == tgt_letter:
#             total += 6
#         else:
#             total += (mapping[tgt_letter] - mapping[curr_letter]) % 6
#         curr_letter = tgt_letter

#     print(total)
    
from collections import Counter

def get_total_distance(line):
    mapping = {"r" : 1, "o" : 2, "y" : 3, "g" : 4, "b" : 5, "v" : 6}
    
    curr_letter = 'r'
    
    total = 0
    
    for tgt_letter in line:
        if curr_letter == tgt_letter:
            total += 6
        else:
            total += (mapping[tgt_letter] - mapping[curr_letter]) % 6
        curr_letter = tgt_letter

    return total

rank = {"r" : 1, "v" : 2, "b" : 3, "g" : 4, "y" : 5, "o" : 6}

with open("data/day2.txt") as file:
    first_line = file.readline().rstrip("\n")
    
    sorted_line = sorted(first_line, key=rank.get)
    
    print(get_total_distance(sorted_line))
    
