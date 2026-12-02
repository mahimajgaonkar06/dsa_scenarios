# A hospital maintains patient information using a doubly linked list.
# Each node contains Patient ID, Patient Name, Age, and Fees.
#
# Requirements:
# 1. Add a new patient.
# 2. Search for a patient using Patient ID.
# 3. Update patient fees.
# 4. Delete a patient who has been discharged.
# 5. Display all patients.
# 6. Find the patient with the highest fees.
# 7. Display patients whose fees are below a specified limit.



class Node:
    def __init__(self,id,name,age,fees):
        self.id=id
        self.name=name
        self.age=age
        self.fees=fees
        self.next=None
        self.prev=None

class hospital:
    def __init__(self):
        self.head=None
    
    def add_new(self,id,name,age,fees):
        new_node=Node(id,name,age,fees)

        if self.head==None:
            self.head=new_node

        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next

            temp.next=new_node
            new_node.prev=temp

    def del_p(self,id):
        if self.head.id==id:
            self.head=self.head.next

            if self.head!=None:
                self.head.prev=None

        else:
            temp=self.head
            while temp!=None:
                if temp.next.id==id:
                    temp.next=temp.next.next

                    if temp.next!=None:
                        temp.next.prev=None

                    print("deleted")
                    return

                temp=temp.next

            print("not found")


    def disp_all(self):
        temp=self.head
        while temp!=None:
            print(temp.name)
            temp=temp.next


    def search(self,id):
        temp=self.head
        while temp!=None:
            if temp.id==id:
                print("found")
                return

            temp=temp.next
        print("not found")



    def update_fees(self,id,fees):
        temp=self.head

        while temp!=None:
            if temp.id==id:
                temp.fees=fees
                print("updated")
                return

            temp=temp.next

    def high_fees(self):
        temp=self.head
        high=self.head

        while temp!=None:
            if temp.fees>high.fees:
                high=temp
            temp=temp.next
        print("high",high.fees)

    def spc_limit(self,limit):
        temp=self.head
        while temp!=None:
            if temp.fees<limit:
                print(temp.name,temp.fees)

            temp=temp.next



h=hospital()
h.add_new(101,"mahi",21,200000)
h.add_new(102,"neha",20,15000)
h.add_new(103,"harsh",23,400000)
h.add_new(104,"sam",25,5000)

h.del_p(103)

h.disp_all()

h.search(104)

h.update_fees(101,250000)

h.high_fees()

h.spc_limit(20000)
