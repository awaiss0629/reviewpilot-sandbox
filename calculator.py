def divide(a: float, b: float) -> float:
    return a / b


def average(numbers: list[float]) -> float:
    total = 0.0
    for n in numbers:
        total += n
    return total / len(numbers)
