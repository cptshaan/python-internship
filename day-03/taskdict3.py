words = ["apple", "banana", "avocado", "blueberry", "cherry", "apricot", "cranberry"]

grouped = {}
for word in words:
    grouped.setdefault(word[0], []).append(word)

print(grouped)