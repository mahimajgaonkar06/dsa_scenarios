# Q1. Student Record Management System

# A college stores student roll numbers in a Singly Linked List.

# Initial roll numbers: 101, 102, 103, 104, 105.

# Tasks:
# 1. Create a singly linked list.
# 2. Insert a student at the beginning.
# 3. Insert a student at the end.
# 4. Insert a student at a given position.
# 5. Delete the first student.
# 6. Delete the last student.
# 7. Delete a student using roll number.
# 8. Search for a particular roll number.
# 9. Display all student records.
# 10. Count the total number of students.


class Node:
    def __init__(self,rollno):
        self.data=rollno
        self.next=None

class SLL:
    def __init__(self):
        self.head=None
    
    def insert_beg(self,new_node):
        new_node.next=self.head
        self.head=new_node

    def insert_end(self,new_node):
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next
            temp.next=new_node
    
    def insert_at(self,new_node,pos):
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
            print("list empty")
        else:
            self.head=self.head.next

    def del_last(self):
        if self.head==None:
            print("list empty")
        else:
            temp=self.head
            while temp.next.next!=None:
                temp=temp.next
            temp.next=None

    def del_rollno(self,rollno):
        if self.head==None:
            print("no rollno assigned")
        else:
            temp=self.head
            while temp.next!=None:
                if temp.next.data==rollno:
                    temp.next=temp.next.next
                    return
                temp=temp.next
            print("rollno not found")

    def srch_rollno(self,rollno):
        temp=self.head
        while temp!=None:
            if temp.data==rollno:
                print("rollno found",temp.data)
                return
            temp=temp.next
        print("rollno not found")

    def display(self):
        temp=self.head
        while temp!=None:
            print(temp.data)
            temp=temp.next
        

    def count_tot(self):
        count=0
        temp=self.head
        while temp!=None:
            count+=1
            temp=temp.next
        print("total students: ",count)



s=SLL()
s.insert_beg(Node(105))
s.insert_beg(Node(104))
s.insert_beg(Node(103))
s.insert_beg(Node(102))
s.insert_beg(Node(101))

print("original rollno list: ")
s.display()

print("inserting at end: ")
s.insert_end(Node(106))
s.display()


print("inserting at diff posistion")
s.insert_at(Node(100),4)
s.display()


print("\nAfter deleting first:")
s.del_first()
s.display()

print("\nAfter deleting last:")
s.del_last()
s.display()

print("\nAfter deleting roll number 103:")
s.del_rollno(103)
s.display()

print("\nSearching 104:")
s.srch_rollno(104)

print("\nSearching 999:")
s.srch_rollno(999)

print()
s.count_tot()
