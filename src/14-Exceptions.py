def sum_two_numbers(a: int, b: int):
    try:
        return int(a) + int(b)
    except ValueError:
        print("Two values must be a number!")
        return 0


if __name__ == "__main__":
    num_1 = input("Insert the first number: ")
    num_2 = input("Insert the second number: ")
    print(sum_two_numbers(num_1, num_2))
