filename = "./5/5_1.txt"

range_list = []
id_list = []
with open(filename) as file:
	lines = file.read().splitlines()

	is_range = True
	for line in lines:
		if line == "":
			is_range = False
			continue
		if is_range:
			parts = line.split("-")
			range_list.append( (int(parts[0]), int(parts[1])) )
		else:
			id_list.append(int(line))

print("Ranges:", range_list)
print("IDs:", id_list)

total = 0
for id in id_list:
	for r in range_list:
		if id >= r[0] and id <= r[1]:
			print("ID", id, "is in range", r)
			total += 1
			break

print("Total IDs in range:", total)