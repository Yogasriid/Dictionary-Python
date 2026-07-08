text = "banana"
count = {}

for ch in text:
    count[ch] = count.get(ch, 0) + 1

for key, value in count.items():
    if value > 1:
        print(key, value)