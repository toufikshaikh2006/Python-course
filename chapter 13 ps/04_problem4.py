def divisible5(n):
    if(n%5 == 0):
        return True
    return False

a = [1,2,3435,66,77980,76,544,333,56]

f = list(filter(divisible5, a))
print(f)