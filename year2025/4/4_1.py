filename = "./4/4_1.txt"

lines_item = []
with open(filename) as file:
	lines_item = file.read().splitlines()

print(lines_item)

total = 0
for x in range(len(lines_item)):
	for y in range(len(lines_item[x])):
		print("Checking position:", x, y, "value:", lines_item[x][y])
		if lines_item[x][y] != '@':
			continue
		nei = 0
		if x > 0 and y > 0 and lines_item[x-1][y-1] == '@':
			nei += 1
		if x > 0 and lines_item[x-1][y] == '@':
			nei += 1
		if x > 0 and y < len(lines_item[x]) - 1 and lines_item[x-1][y+1] == '@':
			nei += 1
		if y > 0 and lines_item[x][y-1] == '@':
			nei += 1
		if y < len(lines_item[x]) - 1 and lines_item[x][y+1] == '@':
			nei += 1
		if x < len(lines_item) - 1 and y > 0 and lines_item[x+1][y-1] == '@':
			nei += 1
		if x < len(lines_item) - 1 and lines_item[x+1][y] == '@':
			nei += 1
		if x < len(lines_item) - 1 and y < len(lines_item[x]) - 1 and lines_item[x+1][y+1] == '@':
			nei += 1


		if nei < 4:
			total += 1
			print("Neighbors total:", total, "at", x, y)

print("Line total:", total)