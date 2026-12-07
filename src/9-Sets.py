set_1 = {1, 2, 3, 4, 5}
print(set_1)

set_2 = {"a", "b", ("c", "d")}
print(set_2)

set_3 = {"apple", "banana", frozenset(["cherry", "pineapple"])}
print(set_3)

# print(set_1.union(set_2))
# print(set_1.issuperset([1, 2, 3]))
print(set_1 >= {1, 2, 3})
# print(set_2.issubset({"b", ("c", "d"), "e"}))
# set_1.update([6, 7, 8])
# print(set_1)
