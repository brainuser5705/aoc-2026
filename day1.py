import math

nums = dict()

with open('data/nums.txt') as file:
	
    for line in file:

        num = int(line)

        if nums.get(num):
            nums[num] += 1
        else:
            nums[num] = 1
      
# sort nums by their counts
sorted_nums = sorted(nums.items(), key=lambda num: num[1], reverse=True)


print(math.prod([num for (num, _) in sorted_nums[:3]]))
print([num for (num, _) in sorted_nums[:3]])