num = -1

if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")

a = 31
b = 24

if a > 0 and b > 0:
    print("Both numbers are positive")
else:
    print("At least one number is not positive")


result_ternary = (
    "At least one number is positive"
    if a > 0 or b > 0
    else "Both numbers are not positive"
)
print(result_ternary)

if not a > 0:
    print("a is not positive")
