from random import randint

class Train:

    def __init__(self, trainNo:int):
        self.trainNo = trainNo

    def book(self, fro:str, to:str):
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

    def getstatus(self):
        print(f"Train no: {self.trainNo} is running on time")

    def getfare(self, fro:str, to:str):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(111, 5555)}")

t = Train(12399)
t.book("Mumbai", "Delhi")
t.getstatus()
t.getfare("Mumbai", "Delhi")