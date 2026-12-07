def add_numbers(*args) -> int:
    res = 0
    for n in args:
        res += n
    return res


def sub_positive(a: int, b: int) -> int:
    return a - b if a > b else b - a


def quot_and_mod(a: int, b: int) -> list[int, int]:
    return [a // b, a % b]


def get_namespace() -> str:
    return __name__
