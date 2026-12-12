def Q85_Solution():
    print('Q85.A number is Neon if the sum of the digits of its square equals the number')
    num=list(input("Enter number to check is your number is Neon number or not:"))
    Sum=0
    for i in num:
        Sum+=int(i)*int(i)
    if Sum == int(''.join(num)):
        print("\n😎😎😎 Given number is neon number")
    else:
        print('\n😎😎😎 Given number is not neon number')
    
    print('''\n\nQ85 Solution\n
              num=list(input("Enter number to check is your number is Neon number or not:"))
    Sum=0
    for i in num:
        Sum+=int(i)*int(i)
    if Sum == int(''.join(num)):
        print("Given number is neon number")
    else:
        print('Given number is not neon number')''')
Q85_Solution()