import uuid
from typing import Optional, Iterator


class GenerativeIterator:
    """An iterator that generates a specified number of unique UUID strings."""

    def __init__(self, count: Optional[int] = None) -> None:
        """Initialize the generator with an optional limit."""
        self.count: Optional[int] = count
        self.generated_so_far: int = 0

    def __iter__(self) -> Iterator[str]:
        """Return the iterator instance itself."""
        return self

    def __next__(self) -> str:
        """Generate and return the next unique UUID string."""
        if self.count is not None and self.generated_so_far >= self.count:
            raise StopIteration

        new_id: uuid.UUID = uuid.uuid4()
        self.generated_so_far += 1
        return str(new_id)


user_ids_needed: int = int(input("How many ids would you like to make?: "))

id_generation: GenerativeIterator = GenerativeIterator(count=user_ids_needed)

for uid in id_generation:
    print(f"ID: {uid}")