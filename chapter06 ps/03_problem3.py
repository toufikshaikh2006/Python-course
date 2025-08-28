p1 = "Make a lot of money"
p2 = "Buy a money"
p3 = "click this"

message = input("Enter the comment: ")

if((p1 in message) or (p2 in message) or (p3 in message)):
    print("This comment is spam")

else:
    print("This comment is not a spam")