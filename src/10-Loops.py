# for loop (iterables)

for n in [1, 2, 3, 4, 5]:
    print(n)

l1 = [1, 2, 3, 4, 5]
l2 = ["a", "b", "c", "d", "e"]
for m, n in zip(l1, l2):
    print(m, n, sep=" - ")

l3 = [x * 3 for x in l1 if x % 2 == 0]
print(l3)

# while loop (condition)
i = 0
while i < 5:
    print(i)
    i += 1
