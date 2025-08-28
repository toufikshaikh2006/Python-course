from functools import reduce

l = a = [1,2,35,66,980,76,44,33,56]

def greater(a,b):
    if (a>b):
        return a
    return b

print(reduce(greater,l))