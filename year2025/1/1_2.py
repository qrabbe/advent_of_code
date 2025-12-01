filename = "1_2.txt"

list_of_lines = []

with open(filename) as file:
    for line in file:
        list_of_lines.append(line.rstrip())
        
counter = 50
count_zeros = 0

for line in list_of_lines:
    direction = line[:1]
    steps = int(line[1:])

    print("stepping", direction, steps)
     
    for _ in range(steps):
        if direction == "L":
            counter -= 1
        elif direction == "R":
            counter += 1
        counter %= 100
        if counter == 0:
            count_zeros += 1

    print("counter now at", counter)

print("count of zeros", count_zeros)