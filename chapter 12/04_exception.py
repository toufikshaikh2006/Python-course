try:
    a = int(input("Hey, Enter a number: "))

# except ValueError as v:
#     print("Heyyyy")
#     print(v)

except Exception as e:
    print(e)



print("Thank you")

# Hey, Enter a number: 465
# Thank you

# Hey, Enter a number: zxedxhf
# invalid literal for int() with base 10: 'zxedxhf'
# Thank you