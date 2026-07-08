numbers = [1, 2, 3, 2, 1, 4, 2]
count = {}

for num in numbers:
    count[num] = count.get(num, 0) + 1

print(count)