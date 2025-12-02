filename = "./2/2_1.txt"

items = []

with open(filename) as file:
	items = file.read().split(',')

counter = 0
for el in items:

	bounderies = el.split('-')

	for i in range(int(bounderies[0]), int(bounderies[1]) + 1):
		s = str(i)
		if len(s) % 2 == 0:
			mid = len(s) // 2
			left = s[:mid]
			right = s[mid:]
            # Assuming the task is to check if halves are equal (common for AoC Day 2)
			if left == right:
				print(i)
				counter += i

print("Total count:", counter)