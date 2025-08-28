def main():
    try:
        a = int(input("Hey, Enter a number: "))
        print(a)
        return         
      
    except Exception as e:
        print(e)
        return
                                   
    finally:                                        
        print("Hey I am inside of finally")

 
main()

# Hey, Enter a number: 3464
# 3464
# Hey I am inside of finally

# Hey, Enter a number: dfhjfdjnfvg
# invalid literal for int() with base 10: 'dfhjfdjnfvg'
# Hey I am inside of finally