a = 27
b = 64
c = 36
d = 4
e = 2

print(a + b, a - b, a * b, sep=" | ")  # Show sum, diff and product of two numbers
print(c / d, c // d, sep=" | ")  # Show division of two numbers (float and integer)
print(b % c)  # Show the module of two numbers
print(d**e)  # Show the power of a number

# Comparison operators
greater_than = a > b  # Similar operator: >= (greater or equal)
less_than = a < b  # Similar operator: <= (less or equal)
equals = a == b
not_equals = a != b
print(f"a is greater than b: {greater_than}")
print(f"a is less than b: {less_than}")
print(f"a is equal to b: {equals}")
print(f"a is different from b: {not_equals}")
