# A supermarket maintains product information using a singly linked list.
#  Each node contains Product ID, Product Name, Quantity, and Price.
# Requirements:
# 1.	Add a new product.
# 2.	Search for a product using Product ID.
# 3.	Update product quantity.
# 4.	Delete a product that is discontinued.
# 5.	Display all products.
# 6.	Find the product with the highest price.
# 7.	Display products whose quantity is below a specified limit.


class Node:
    def __init__(self,id,name,qty,price):
        self.id=id
        self.name=name
        self.qty=qty
        self.price=price
        

class SLL:
    def __init__(self):
        self.head=None

    def add_product(self,id,name,qty,price):
        new_node=Node(id,name,qty,price)

        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next

            temp.next=new_node


    def search(self,id):
        temp=self.head
        while temp!=None:
            if temp.id==id:
                print("found: ".temp.name)
                return
            temp=temp.next

        print("not found")

    def update(self,id,qty):
        temp=self.head
        while temp!=None:
            if temp.id==id:
                temp.qty=qty
                print("qty updated")

            temp=temp.next
        print("id not found")


    def delete(self,id):
        temp=self.head

        if self.head.id==id:
            self.head=self.head.next
            print("deleted")

        while temp.next!=None:
            if temp.next.id==id:
                temp.next=temp.next.next
                print("deleted")
                return

            temp=temp.next


    def display(self):
        temp=self.head
        while temp!=None:
            print(temp.name)
            print(temp.id)
            temp=temp.next


    def high(self):
        temp=self.head
        highest=self.head

        while temp!=None:
            if temp.price>highest.price:
                highest=temp
            temp=temp.next

        print("high price: ",highest.price)


        