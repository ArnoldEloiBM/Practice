# Node class to represent each element of the linked list
class Node:
    def __init__(self, data):
        self.data = data      # Store the data
        self.next = None      # Pointer to the next node


# LinkedList class to manage the linked list
class LinkedList:
    def __init__(self):
        self.head = None   # Initially the list is empty

    # Method to add element at the head (top) of the list
    def add_at_head(self, data):
        new_node = Node(data)      # Create a new node
        new_node.next = self.head  # Link the new node to the former head
        self.head = new_node       # Update the head to the new node

    # Method to print the linked list representation
    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")   # Indicates the end of the list

    # Method to search for an item in the linked list
    def search_node(self, item):
        current = self.head
        while current:
            if current.data == item:
                print(f"Found: {item}")
                return True
            current = current.next
        print(f"Not found: {item}")
        return False


# Example usage:
if __name__ == "__main__":
    ll = LinkedList()
    ll.add_at_head(10)
    ll.add_at_head(20)
    ll.add_at_head(30)

    ll.print_list()   # Output: 30 -> 20 -> 10 -> None

    # Example searches
    ll.search_node(20)  # Should print Found: 20
    ll.search_node(40)  # Should print Not found: 40
