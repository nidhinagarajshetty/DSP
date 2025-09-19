class Queue:
    def __init__(self):
        self.queue = []
    def enqueue(self, item):
        self.queue.append(item)
        print(f"enqueue {item}")
    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"
        return f"dequeue {self.queue.pop(0)}"
    def is_empty(self):
        return len(self.queue) == 0
    def size(self):
        return len(self.queue)
    def display(self):
        print("Queue:", self.queue)
q=Queue()
q.enqueue(int(input("enter a item")))
q.enqueue(int(input("enter a item")))
q.enqueue(int(input("enter a item")))
q.display()
print(q.size())
print(q.is_empty())
print(q.dequeue())
q.display()