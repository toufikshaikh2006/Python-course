def greatest(a, b, c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>b and c>b):
        return c
    
a = 1 
b = 7
c = 6


print(greatest(a, b, c))