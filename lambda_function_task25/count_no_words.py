with open("sample.txt", "r") as file:
    content = file.read()

words = content.split()
print("Word count:", len(words))