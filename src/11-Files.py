# sample = open("./res/sample.txt", "r", encoding="UTF-8")
with open("./res/sample.txt", "r", encoding="UTF-8") as sample:
    content = sample.read()
    print(content)

with open("./res/letter.txt", "w", encoding="UTF-8") as letter:
    letter.write("Hello world!")
    letter.write("\nBye world!")
