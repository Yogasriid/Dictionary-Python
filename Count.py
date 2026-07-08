text = "education"
count = {}

for ch in text:
    if ch in "aeiou":
        count[ch] = count.get(ch, 0) + 1

print(count)