from stack import Stack


class Node:
    def __init__(self, base: str) -> None:
        self.base = base
        self.next: "Node | None" = None
        
        
class DnaSequence:
    def __init__(self) -> None:
        self.head: Node | None = None

    def load_data(self, csv_file: str) -> None:
        # TODO: implement me
        pass
    
    def find_node(self, position: int) -> Node:
        # TODO: implement me
        return None

    def get_range(self, start: int, end: int) -> str:
        # TODO: implement me
        return ""

    def reverse_complement(self) -> str:
        # TODO: implement me
        return ""


    def __repr__(self) -> str:
        # TODO: implement me
        return ""

    
def main() -> None:
    sequence = DnaSequence()
    sequence.load_data("demo-sequence.txt")
    print("Result:", sequence)
    
    rev_complement = sequence.reverse_complement()
    print("Original sequence: ", sequence)
    print("Reverse complement:", rev_complement)


if __name__ == "__main__":
    main()
