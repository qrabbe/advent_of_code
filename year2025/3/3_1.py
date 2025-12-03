filename = "./3/3_1.txt"

lines = []

with open(filename) as file:
	lines= file.read().splitlines()

total = 0

for line in lines:
	utan_sist = line[:-11]

	max_value = max(utan_sist)
	max_pos = utan_sist.index(max_value)


	max_second = max(line[max_pos+1:])
	total += 10 * int(max_value) + int(max_second)

print("Total sum:", total)