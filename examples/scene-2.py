# Q. Employee Record Management System
# A company stores employee IDs in a Singly Linked List.

# Initial employee IDs:

# 101, 102, 103, 104, 105

# Write a Python program to perform the following operations:
# 1. Create the Singly Linked List with the given employee IDs.
# 2. Insert employee ID 100 at the beginning.
# 3. Insert employee ID 106 at the end.
# 4. Insert employee ID 110 at position 3.
# 5. Delete the first employee.
# 6. Delete the last employee.
# 7. Search for employee ID 104.
# 8. Delete employee ID 103.
# 9. Display the final linked list.
# 10. Count the total number of employees.


class Node:
    def __init__(self,id):
        self.data=id
        self.next=None

class SLL():
    def __init__(self):
        self.head=None

    def at_beg(self,new_node):
        new_node.next=self.head
        self.head=new_node

    def at_end(self,new_node):
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        temp.next=new_node
        

    def at_pos(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            temp=self.head
            i=1
            while i!=pos-1:
                temp=temp.next
                i+=1
            new_node.next=temp.next
            temp.next=new_node

    def del_first(self):
        if self.head==None:
            print("empty")
        else:
            self.head=self.head.next

    def del_last(self):
        if self.head==None:
            print("empty")
        else:
            temp=self.head
            while temp.next.next!=None:
                temp=temp.next
            temp.next=None

    def del_spc(self,id):
        if self.head==None:
            print("empty")
        else:
            temp=self.head
            while temp.next!=None:
                if temp.next.data==id:
                    temp.next=temp.next.next
                    return
                temp=temp.next
            print("not found")


    def search(self,id):
        if self.head==None:
            print("empty")
        else:
            temp=self.head
            while temp!=None:
                if temp.data==id:
                    print("found it: ",temp.data)
                    return
                temp=temp.next
            print("not found")

    def display(self):
        if self.head==None:
            print("empty")
        else:
            temp=self.head
            while temp!=None:
                print(temp.data)
                temp=temp.next
            
    def count_all(self):
        count=0
        temp=self.head
        while temp!=None:
            count+=1
            temp=temp.next
        print("total: ",count)



s1=SLL()

print("original")
s1.at_beg(Node(105))
s1.at_beg(Node(104))
s1.at_beg(Node(103))
s1.at_beg(Node(102))
s1.at_beg(Node(101))

s1.display()

print("adding at begining: ")
s1.at_beg(Node(100))
s1.display()

print("adding at end: ")
s1.at_end(Node(106))
s1.display()

print("at pos 3")
s1.at_pos(Node(110),3)
s1.display()

print("del first employee")
s1.del_first()
s1.display()

print("del last")
s1.del_last()
s1.display()

print("del 103")
s1.del_spc(103)
s1.display()

print("total employees: ")
s1.count_all()
