'''#name = input("Enter your name:")
#print
#date = input("Enter date")

#print(f"Dear, {name}\nYou are selected!\n{date}")'''




letter = ''' Dear <|Name|>,
You are selected!
<|Date|>'''

print(letter.replace("<|Name|>", "Toufik").replace("<|Date|", "24 september 2025"))