from stack import Stack


class Node:
    def __init__(self, base: str) -> None:
        self.base = base
        self.next: "Node | None" = None
        
        
class DnaSequence:
    def __init__(self) -> None:
        self.head: Node | None = None

    # Please for next time, have the parameter 'csv_file' reflect
    # the nature of what is tasked of us, which is reading a
    # 'txt_file' instead, as it is time consuming to solve the riddle
    # of whether to implement the function for csv or txt files, thank you.
    def load_data(self, csv_file: str) -> None:
        with open(csv_file, "r") as file:
            first_line = file.readline().strip()
            second_line = file.readline().strip()
            third_line = file.readline().strip()
            fourth_line = file.readline().strip()
            fifth_line = file.readline().strip()

        sequenceArr = first_line
        tail = None

        for element in sequenceArr:
            node = Node(element)
            if self.head is None:
                self.head = node
            else:
                tail.next = node
            tail = node

        substitution_parts = second_line.split(">")
        position = int(substitution_parts[0][:-1])
        new_base = substitution_parts[-1][-1]
        self.substitution(position, new_base)

        deletion_positions = third_line.strip()[:-3].split("_")
        if len(deletion_positions) == 1:
            position_start = int(deletion_positions[0])
            position_end = position_start
        else:
            position_start = int(deletion_positions[0])
            position_end = int(deletion_positions[1])
        self.deletion(position_start, position_end)

        insertion_positions, add_sequence = fourth_line.strip().split("ins")
        position_start, position_end = map(int, insertion_positions.split("_"))
        self.insertion(position_start, position_end, add_sequence)

        insertion_positions, copied_positions = fifth_line.strip().split("ins")
        position_start, position_end = map(int, insertion_positions.split("_"))
        copy_start, copy_end = map(int, copied_positions.split("_"))
        add_sequence = self.get_range(copy_start, copy_end)
        self.insertion(position_start, position_end, add_sequence)

    
    def find_node(self, position: int) -> Node:
        current = self.head
        current_position = 1
        while current is not None and current_position < position:
            current = current.next
            current_position += 1

        return current


    def get_range(self, start: int, end: int) -> str:
        current = self.find_node(start)

        bases = []
        position = start
        while position <= end:
            bases.append(current.base)
            current = current.next
            position += 1

        return "".join(bases)


    def reverse_complement(self) -> str:
        map_dict = {
            "G": "C",
            "C": "G",
            "A": "T",
            "T": "A"
        }

        bases = Stack()
        current = self.head
        while current is not None:
            bases.push(current.base)
            current = current.next

        reverse_complement = []
        while not bases.is_empty():
            reverse_complement.append(map_dict[bases.pop()])

        return "".join(reverse_complement)


    def substitution(self, position: int, new_base: str) -> None:
        node = self.find_node(position)
        node.base = new_base


    def deletion(self, position_start: int, position_end: int) -> None:
        end_node = self.find_node(position_end)
        after_range = end_node.next
        previous_node = self.find_node(position_start - 1)
        previous_node.next = after_range


    def insertion(self, position_start: int, position_end: int, add_sequence: str) -> None:
        start_node = self.find_node(position_start)
        end_node = self.find_node(position_end)

        first_inserted = Node(add_sequence[0])
        start_node.next = first_inserted
        tail = first_inserted
        for base in add_sequence[1:]:
            tail.next = Node(base)
            tail = tail.next
        tail.next = end_node
    

    def __repr__(self) -> str:
        bases = []
        current = self.head
        while current is not None:
            bases.append(current.base)
            current = current.next
        return "".join(bases)

    
def main() -> None:
    sequence = DnaSequence()
    sequence.load_data("demo-sequence.txt")
    print("Result:", sequence)
    
    rev_complement = sequence.reverse_complement()
    print("Original sequence: ", sequence)
    print("Reverse complement:", rev_complement)


if __name__ == "__main__":
    main()
