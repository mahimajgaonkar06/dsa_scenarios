class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Queue:
    def __init__(self):
        self.front=None
        self.rear=None

    def enqueue(self,new_node):
        if self.rear!=None:
            self.rear.next=new_node
            self.rear=new_node

        else:
            self.front=self.rear=new_node


    def dequeue(self):
        if self.front!=None:
            self.front=self.front.next
            if self.front==None:
                self.rear=None
        else:
            print("empty")

    def display(self):
        temp=self.front
        while temp!=None:
            print(temp.data)
            temp=temp.next



q1=Queue()
q1.enqueue(Node(10))
q1.enqueue(Node(20))
q1.enqueue(Node(30))
q1.enqueue(Node(15))
q1.enqueue(Node(21))
q1.enqueue(Node(57))

q1.display()

q1.dequeue()

q1.display()