marks = { 
    "Harry": 100,
    "Shubham": 56,
    "Rohan": 23,
    0: "Harry"
}

#print(marks.items())
#print(marks.keys())
#print(marks.values())
#marks.update({"Harry": 99})
marks.update({"Harry": 99 , "tipu": 98})
#print(marks)

print(marks.get("Harry2")) # print None 
print(marks["Harry2"]) # Returns an error 