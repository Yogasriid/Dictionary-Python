text = "ab123cd45"
count = {}

for ch in text:
    if ch.isdigit():
        count[ch] = count.get(ch, 0) + 1

print(count)