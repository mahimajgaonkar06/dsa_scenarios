# Railway Reservation System

# A railway reservation system maintains recently booked tickets using a Stack. The latest booking is cancelled first.

# Ticket IDs:

# 101, 102, 103, 104, 105

# Requirements:
# 1. Push a ticket ID whenever a ticket is booked.
# 2. Display all booked ticket IDs.
# 3. Cancel the most recently booked ticket.
# 4. Display the cancelled ticket ID.
# 5. Search for a particular ticket ID.
# 6. Display the total number of booked tickets.
# 7. Check whether the stack is empty


class stack:
    def __init__(self):
        self.stack=[]
    
    def push(self,id):
        self.stack.append(id)

    def display(self):
        print("booked ticket IDs: ",self.stack)

    def pop(self):
        if len(self.stack)==0:
            print("no bookings")
        else:
            ticket=self.stack.pop()
            print("cancelled booking: ",ticket)

    def search(self,id):
        if id in self.stack:
            print("ticket found")
        else:
            print("ticket not found")
        
    def count(self):
        print("total number of tickets: ",len(self.stack))


    def is_empty(self):
        if self.stack==0:
            print("empty")
        else:
            print("not empty")


s=stack()

s.push(101)
s.push(102)
s.push(103)
s.push(104)
s.push(105)

s.display()

s.pop()

s.search(103)

s.count()

s.is_empty()

            

    