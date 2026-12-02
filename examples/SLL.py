# node will be created here

class Node:
    def __init__(self,val):
        self.num=val
        self.adr=None

class Singly:
    # to create head and to initalize it to None
    def __init__(self):
        self.head=None

    def create(self,newnode):
        if self.head==None:
            self.head=newnode
        else:
            temp=self.head
            while temp.adr!=self.head:
                temp=temp.adr
            temp.adr=newnode  
        newnode.adr=self.head  
    def insert(self,newnode,pos):
        if pos==1:
            newnode.adr=self.head
            self.head=newnode
            temp=self.head
            while temp.adr!=self.head:
                temp=temp.adr
            temp.adr=self.head
        else:
            p=1
            temp=self.head
            while(p!=pos-1):
                temp=temp.adr
                p+=1
            newnode.adr=temp.adr
            temp.adr=newnode

    def delete(self,val):
        temp=self.head
        prev=None
        if temp.num==val:
            self.head=temp.adr
            while temp.next!=self.head:
                temp=temp.next
            temp.next=self.head
        else:
            while(temp.num!=val):
                prev=temp
                temp=temp.adr
                if temp==self.head:
                    print("value not present")
                    return
            prev.adr=temp.adr

    def del_first(self):
        if self.head==None:
            return
        self.head=self.head.adr


    def del_last(self):
        if self.head==None:
            return
        
        if self.head.adr is None:
            self.head=None
            return

        temp=self.head
        while(temp.adr.adr):
            temp=temp.adr
        temp.adr=None

    def mid(self):
        slow=self.head
        fast=self.head

        while fast and fast.adr:
            slow=slow.adr
            fast=fast.adr.adr

        if slow:
            print("middle node: ",slow.num)


    def reverse(self):
        prev=None
        temp=self.head

        while temp:
            nextnode=temp.adr
            temp.adr=prev
            prev=temp
            temp=nextnode
        self.head=prev

    def cons_sum(self):
        temp=self.head
        while temp and temp.adr:
            print("sum: ",temp.num+temp.adr.num)
            temp=temp.adr
    def print(self):
        temp=self.head
        while(temp):
            print(temp.num)
            temp=temp.adr

s=Singly()
n1=Node(10)
n2=Node(20)
n3=Node(30)
n4=Node(55)

s.create(n1)
s.create(n2)
s.create(n3)

s.insert(n4,2)
print("before deletion")
s.print()

# s.delete(30)
# print("after delete")

s.mid()


print("reversing list: ")
s.reverse()
s.print()

print("consecutive sum: ")
s.cons_sum()

print("del first node: ")
s.del_first()
s.print()

print("del last node")
s.del_last()
s.print()