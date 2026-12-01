# Queue — Ticket Booking System
# A railway ticket counter maintains customers using a Queue. 
# The customer who arrives first is served first.
# Customer token numbers:
# 11, 22, 33, 44, 55
# Requirements:
# 1.	Add a customer to the queue.
# 2.	Display the next customer.
# 3.	Serve and remove the first customer.
# 4.	Display all waiting customers.
# 5.	Search for a particular token number.
# 6.	Display the total number of customers.
# 7.	Check whether the queue is full or empty.


class ticketQueue:
    def __init__(self):
        self.queue=[]

    def enqueue(self,token):
        self.queue.append(token)
    
    def display_next(self):
        if len(self.queue)==0:
            print("queue empty")
        else:
            print("next customer: ",self.queue[0])

    def dequeue(self):
        print("customer served",self.queue.pop(0))

    def display_all(self):
        if len(self.queue)==0:
            print("queue empty")
        else:
            print("list of waiting customers: ",self.queue)

    def search(self,token):
        if token in self.queue:
            print("found")
        else:
            print("not found")

    def count_cust(self):
        print("total customers:",len(self.queue))



q=ticketQueue()

q.enqueue(11)
q.enqueue(22)
q.enqueue(33)
q.enqueue(44)

q.display_next()

q.dequeue()

q.display_all()

q.search(33)

q.count_cust()


