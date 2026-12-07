# First exercise

"""Calculate the difference in percentage between ultimate course (1.5 hours)
- the fastest course (2.5 hours)
- average (4 hours)
- the slowest course (7 hours)"""


def solution_1(mode: str = "undefined") -> str:
    diff = 0
    if mode == "A" or mode == "a":
        diff = (2.5 - 1.5) / 2.5
    elif mode == "B" or mode == "b":
        diff = (4 - 1.5) / 4
    elif mode == "C" or mode == "c":
        diff = (7 - 1.5) / 7
    else:
        return "Invalid course selected!"
    diff *= 100
    return f"The difference is {diff:.2f}%"


""" Calculate the residual material
- Raw average (5 hours)
- Raw ultimate (3.5 hours)
"""


def solution_2():
    avg_reduction = ((5 - 4) / 5) * 100
    ult_reduction = ((3.5 - 1.5) / 3.5) * 100
    return f"Average reduction: {avg_reduction:.2f}%, Ultimate reduction: {ult_reduction:.2f}%"


"""
A person speaks a two words per second. The program should calculate how many time it
will take to read a sentence (given for the user) and how many words are spoken
"""


def solution_3(phrase: str, speaker=None) -> str:
    words = len(phrase.split(" "))
    time_in_seconds = words / 2
    if speaker == "fast":
        time_in_seconds = words / 2.6
    return f"The user took {time_in_seconds:.2f} seconds to pronounce the sentence, and a total of {words} words were spoken."


if __name__ == "__main__":
    # print("----------------------------")
    # print("Choose the course to compare")
    # print("- A: 2.5 hours")
    # print("- B: 4 hours")
    # print("- C: 7 hours")
    # selected_mode = input("> ")
    # print(solution_1(selected_mode))
    # print("----------------------------")
    # print(solution_2())
    # print("----------------------------")
    sentence = input("Enter a sentence\n> ")
    print(solution_3(sentence, "fast"))
