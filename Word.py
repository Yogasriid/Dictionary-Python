text = "python is easy python is powerful"
words = text.split()
count = {}

for word in words:
    count[word] = count.get(word, 0) + 1

print(count)