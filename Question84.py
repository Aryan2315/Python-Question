def Q84_Solution():
    print('Q84.A number is strong if the sum of factorial of its digits equals the number itself')
    num=list(input("Enter your number to check is it Strong number or not:"))
    Sum=0
    for i in num:
        fact=1
        for j in range(1,int(i)+1):
            fact*=j
        Sum+=fact
    if Sum==int(''.join(num)):
        print("Given number is Strong number")
    else:
        print("Given number is not strong number")
    print('''\n\nQ84 Solution\n
              num=list(input("Enter your number to check is it Strong number or not:"))
    Sum=0
    for i in num:
        fact=1
        for j in range(1,int(i)+1):
            fact*=j
        Sum+=fact
    if Sum==int(''.join(num)):
        print("Given number is Strong number")
    else:
        print("Given number is not strong number")''')
Q84_Solution()