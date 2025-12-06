import re


filename = "./6/6_1.txt"

nums = []
ops = []
with open(filename) as file:
	lines = file.read().splitlines()
	for line in lines:
		if "+" in line or "*" in line:
			ops =  line.lstrip().split()
		else:
			parts = line.lstrip().split()
			nums.append(parts)


print("Total lines:", nums)
print("Total lines:", ops)


total = 0
for i in range(len(ops)):
	if ops[i] == "+":
		sub = 0
		for j in range(len(nums)):
			sub += int(nums[j][i])
	if ops[i] == "*":
		sub = 1
		for j in range(len(nums)):
			sub *= int(nums[j][i])
	total += sub

print("Final total:", total)