filename = "./2/2_2.txt"

items = []

with open(filename) as file:
	items = file.read().split(',')

counter = 0
for el in items:

	bounderies = el.split('-')

	for i in range(int(bounderies[0]), int(bounderies[1]) + 1):
		s = str(i)
		for parts in range(2, len(s) + 1):
			if len(s) % parts == 0:
				split_size = len(s) // parts
				parts_list = [s[i * split_size:(i + 1) * split_size] for i in range(parts)]
				if all(p == parts_list[0] for p in parts_list):
					print(i)
					counter += int(i)
					break

print("Total count:", counter)