try:
    a = int(input("Hey, Enter a number: "))

except Exception as e:
    print(e)

else:
    print("I am inside else")

# Hey, Enter a number: 809
# I am inside else

#     Hey, Enter a number: tujdr
# invalid literal for int() with base 10: 'tujdr'