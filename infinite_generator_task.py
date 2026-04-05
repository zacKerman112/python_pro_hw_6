from typing import Iterator


def even_numbers_generator() -> Iterator[int]:
    """An infinite generator that yields even numbers starting from 0."""
    n: int = 0
    while True:
        yield n
        n += 2


gen: Iterator[int] = even_numbers_generator()

with open("evens.txt", "w", encoding="utf-8") as file:
    for _ in range(100):
        number: int = next(gen)
        file.write(str(number) + "\n")

print("The file 'evens.txt' has been made successfully")