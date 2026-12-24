with open("input.txt", "r") as source:
    content = source.read()

with open("copy.txt", "w") as dest:
    dest.write(content)

print("Copied contents from input.txt to copy.txt")