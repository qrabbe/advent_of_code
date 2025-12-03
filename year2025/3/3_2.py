filename = "./3/3_2.txt"

lines = []

with open(filename) as file:
	lines= file.read().splitlines()

total = 0

def find_biggest(stack):
	max_value = -1
	max_pos = -1
	for i in range(len(stack)):
		value = int(stack[i])
		if value > max_value:
			max_value = value
			max_pos = i
	return max_pos

for stack in lines:
	subtotal = 0
	max_index = -1
	for n in range(0, 12):
		print("Input Line:", stack, n)
		start = max_index + 1
		end = len(stack) - (11 - n)
		substack = stack[start:end]
		remainder = stack[end:]
		print("Substack:", substack, "Remainder:", remainder)
		rel_pos = find_biggest(substack)
		max_index = start + rel_pos

		print("Biggest value:", stack[max_index], "at", max_index)

		subtotal += pow(10, 11 - n) * int(stack[max_index])
		# print("Subtotal for this step:", subtotal)
	total += subtotal
	print(subtotal)
print("Total sum:", total)