# A library maintains book information using a singly linked list.
# Each node contains Book ID, Book Name, Author, and Price.
#
# Requirements:
# 1. Add a new book.
# 2. Search for a book using Book ID.
# 3. Update book price.
# 4. Delete a book that is no longer available.
# 5. Display all books.
# 6. Find the book with the highest price.
# 7. Display books whose price is below a specified limit.


class Node:
    def __init__(self,id,book,author,price):
        self.id=id
        self.book=book
        self.author=author
        self.price=price
        self.next=None

class library:
    def __init__(self):
        self.head=None

    def add_book(self,id,book,author,price):
        newnode=Node(id,book,author,price)

        if self.head==None:
            self.head=newnode

        else:
            temp=self.head

            while temp.next!=None:
                temp=temp.next
            temp.next=newnode


    def del_book (self,id):
        if self.head.id==id:
            self.head=self.head.next

        else:
            temp=self.head
            while temp.next!=None:
                if temp.next.id==id:
                    temp.next=temp.next.next
                    print("dleted")
                temp=temp.next
                

    def display_all(self):
        temp=self.head
        while temp!=None:
            print(temp.id,temp.book)
            temp=temp.next


    def search(self,id):
        temp=self.head
        while temp!=None:
            if temp.id==id:
                print("found")
                return
            temp=temp.next

        print("not found")


    def update_prc(self,price,id):
        temp=self.head
        while temp!=None:
            if temp.id==id:
                temp.price=price
                print("updated")
                return
            temp=temp.next

        print("id not found")


    def high(self):
        temp=self.head
        high=self.head

        while temp!=None:
            if temp.price>high.price:
                high=temp

            temp=temp.next
        print("highest: ",high.price)


    def disp_limit(self,limit):
        temp=self.head
        while temp!=None:
            if temp.price<limit:
                print(temp.book,temp.price)

            temp=temp.next


s=library()
s.add_book(1,"python","abc",300)
s.add_book(2,"java","pqr",450)
s.add_book(3,"DSA","lmn",350)
s.add_book(4,"ADBMS","def",100)

s.display_all()

s.del_book(2)

s.display_all()

s.search(4)

s.update_prc(550,3)

s.high()

s.disp_limit(200)
