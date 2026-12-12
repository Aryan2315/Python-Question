def Q87_Solution():
    print('Q87.A number is Sunny if the next number (n+1) is a perfect square')
    num=input("Enter number to check is your number is sunny or not:")
    for i in range(1,len(num)-1):
        if int(num[i+1]) not in [1,4,9]:
            print("given number is not sunny number")
            break
    else:
        print("Given number is sunny number")
    
    print("""\n\nQ87 Solution\n
          num=input("Enter number to check is your number is sunny or not:")
    for i in range(1,len(num)-1):
        if int(num[i+1]) not in [1,4,9]:
            print("given number is not sunny number")
            break
    else:
        print("Given number is sunny number")""")


            
Q87_Solution()