class Stack:
    def __init__(self) -> None:
        self.elements = []

    def push(self, item: str) -> None:
        self.elements.append(item)

    def pop(self) -> str:
        if self.is_empty():
            raise IndexError("You are attempting to pop an element from an empty stack, not cool :(")
        return self.elements.pop()

    def is_empty(self) -> bool:
        return len(self.elements) == 0

