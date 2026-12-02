# 9. Queue — Hospital Patient Management
# A hospital maintains patient records using a Queue. Patients are 
# treated in the order in which they arrive.
# Each patient contains:
# Patient ID, Patient Name and Age
# Requirements:
# 1.	Add a patient to the queue.
# 2.	Display the next patient to be treated.
# 3.	Remove a patient after treatment.
# 4.	Display all waiting patients.
# 5.	Search for a particular patient using Patient ID.
# 6.	Display the total number of waiting patients.
# 7.	Check whether the queue is empty.
# Write the following functions:
# •	enqueue()
# •	dequeue()
# •	front()
# •	search()
# •	display()
# •	count()
# •	is_empty()


class hospitalqueue:
    def __init__(self):
        self.queue=[]

    # adding the patients
    def enqueue(self,patient):
        self.queue.append(patient)

    def display_all(self):
        for patient in self.queue:

            print("waiting patients: ",patient["name"])

    # removing patients after treatment
    def dequeue(self):
        if len(self.queue)==0:
            print("no patients")
        else:
            patient=self.queue.pop(0)
            print("patient treated : ",patient["id"],patient["name"])
# next patient to be treated
    def display_next(self):
        patient=self.queue[0]
        print("Next patient: ",patient["name"])


    def search(self,id):
        for patient in self.queue:
            if patient["id"]==id:

                print("patient found")
                print("patient details: ",patient)
                return
            
        print("not found")

    def count_pat(self):
        count=0
        if len(self.queue)==0:
            print("no patients")
        else:
            print("total patients: ",len(self.queue))

    def is_empty(self):
        if len(self.queue)==0:
            print("empty")
        else:
            print("not empty")


q=hospitalqueue()

q.enqueue({"id":10,"name":"mahi","age":21})
q.enqueue({"id":11,"name":"neha","age":20})
q.enqueue({"id":12,"name":"harsh","age":22})
q.enqueue({"id":13,"name":"ayodhya","age":19})

q.display_all()

q.dequeue()

q.display_next()

q.search(10)

q.count_pat()

