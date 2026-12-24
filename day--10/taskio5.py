filename = "my_story.txt"

with open(filename, "r") as file:
    text = file.read()

words = text.split()
print(f"Total words in {filename}: {len(words)}")