class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class SLL:
    def __init__(self):
        self.head=None
    
    def insertEnd(self,new_node):
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next
            temp.next=new_node
            new_node.next=None

    def insert_beg(self,new_node):
        new_node.next=self.head
        self.head=new_node

    def insert_at(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node

        else:
            temp=self.head
            i=1
            while(i!=pos-1):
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


    def display(self):
        if self.head==None:
            print("empty")
        else:
            temp=self.head
            while temp!=None:
                print(temp.data)
                temp=temp.next
    
    def count(self):
        cnt=0
        temp=self.head
        while temp!=None:
            count+=1
            temp=temp.next

        print("count: ",count)


s=SLL()
s.insert_beg(Node(105))
s.insert_beg(Node(104))
s.insert_beg(Node(103))
s.insert_beg(Node(102))
s.insert_beg(Node(101))

s.display()

            
