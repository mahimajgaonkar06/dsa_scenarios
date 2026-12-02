# A railway reservation system maintains recently booked tickets using a stack. The latest booking is cancelled first.

# Requirements:
# 1. Push a ticket ID whenever a      ticket is booked.
# 2. Display all booked ticket IDs.
# 3. Cancel the most recently booked      ticket.
# 4. Display the cancelled ticket ID.
# 5. Search for a particular ticket      ID.
# 6. Display the total number of      booked tickets.
class ticket_node:
    def __init__(self,id,name,price):
        self.id=id
        self.name=name
        self.price=price

class railway:
    def __init__(self):
        self.stack=[]

    def add_ticket(self,id,name,price):
        t=ticket_node(id,name,price)
        self.stack.append(t)
        print("ticket booked",t)

    def display(self):
        print("displaying tickets: ")

        for ticket in self.stack:
            print(ticket.id,ticket.name,ticket.price)


    def cancel(self):
        if len(self.stack)==0:
            print("empty")
        cancelled=self.stack.pop()
        print("cancelled ticket: ",cancelled.name)


    def search(self,id):
        for ticket in self.stack:
            if ticket.id==id:
                print("found",ticket.id)
                return
            
        print("not found")

    def count(self):
        print("total tickets: ",len(self.stack))



s=railway()

s.add_ticket(101,"mahi",300)
s.add_ticket(102,"neha",200)
s.add_ticket(103,"harsh",450)
s.add_ticket(104,"ayodhya",890)
s.add_ticket(105,"sam",150)

s.display()

s.cancel()

s.search(104)

s.count()