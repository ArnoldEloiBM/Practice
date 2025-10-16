class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def add_node(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=" ")
            curr = curr.next
        print()

    # 1. search_node method
    def search_node(self, item):
        curr = self.head
        while curr:
            if curr.data == item:
                print("Found")
                return
            curr = curr.next
        print("Not Found")
