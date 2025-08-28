a = 89

def fun():
    global a
    a = 3
    print(a)

fun()
print(a)

# 3
# 3

#global a
# 3
# 89