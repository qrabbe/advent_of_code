filename = "./5/5_2.txt"

range_list = []
with open(filename) as file:
	lines = file.read().splitlines()

	for line in lines:
		if line.strip() == "":
			break
		parts = line.split("-")
		range_list.append( (int(parts[0]), int(parts[1])) )

print("Ranges:", range_list)

max_id = int(max(r[1] for r in range_list))
print ("Max ID:", max_id)

# total = 0
# for id in range(0, max_id+1):
# 	print("Checking ID:", id, "percent complete:", (id/max_id)*100.0)
# 	in_range = False
# 	for r in range_list:
# 		if r[0] <= id <= r[1]:
# 			in_range = True
# 	if in_range:
# 		total += 1
# 		print("Found ID:", id)
# 		continue

# print("Total IDs in ranges:", total)