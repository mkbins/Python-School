def task_list():
    tasks = {f"task {n}": [] for n in range(1, 3)}
    for t in tasks.items():
        name = input("Insert a username: ")
        age = input("Insert the user age: ")
        tasks[t[0]].extend([name, age])
    return tasks


def fibonacci(limit: int):
    sequence = [0, 1]
    a, b = 0, 1
    while a + b < limit:
        sequence.append(a + b)
        a, b = b, a + b
    return sequence
