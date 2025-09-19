class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def append(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current= self.head
        while current.next:
            current = current.next
        current.next = new_node
    def delete_at_beginning(self):
        if self.head is None:
            print("List is empty")
            return
        print("Deleted:", self.head.data)
        self.head = self.head.next
    def delete_at_end(self):
        if self.head is None:
            print("List is empty")
            return
        if self.head.next is None:
            print("Deleted:", self.head.data)
            self.head = None
            return
        prev=self.head
        current = self.head.next
        while current.next:
            prev = current
            current = current.next
        print("Deleted:", current.data)
        prev.next = None
    def delete_at_position(self, position):
        if self.head is None:
            print("List is empty")
            return
        if position ==1:
            print("Deleted:", self.head.data)
            self.head = self.head.next
            return
        current = self.head
        prev = None
        count = 1
        while current and count < position:
            prev = current
            current = current.next
            count += 1
        if current is None:
            print("Position does not exist")
            return
        print("Deleted:", current.data)
        prev.next = current.next
    def display(self):
        if self.head is None:
            print("List is empty")
            return
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")     

sll= SinglyLinkedList()
sll.append(10)
sll.append(20)
sll.append(30)
sll.append(40)
sll.display()
sll.delete_at_beginning()
sll.display()
sll.delete_at_end()
sll.display()
sll.delete_at_position(1)
sll.display()