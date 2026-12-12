def Q86_Solution():
    print('Q86.A number is Armstrong if the sum of each digit raised to the power of total equal to number')
    num=input("Enter your number:")
    L_num=len(num)
    Sum=0
    for i in num:
        Sum+=int(i)**L_num
    if Sum==int(num):
        print("👉👉 Given number is Armstrong number......")
    else:
        print("👉👉 Given number is not Armstrong......")
        
    print('''\n\nQ86 Solution\n
              num=input("Enter your number:")
    L_num=len(num)
    Sum=0
    for i in num:
        Sum+=int(i)**L_num
    if Sum==int(num):
        print("Given number is Armstrong number......")
    else:
        print("Given number is not Armstrong......")''')
Q86_Solution()