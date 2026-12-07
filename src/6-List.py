numbers = [1, 2, 3, 4, 5]
letters = list("abcdef")

numbers.append(6)
print(numbers)

letters.extend(["g", "h", "i"])
print(letters)

numbers.insert(0, 0)
print(numbers)

letters.pop(1)
print(letters)

letters.remove("c")
print(letters)

print(letters.index("e"))
