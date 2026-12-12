def Q110_Solution():
    print('Q_110.Find and print the nth Magic number')
    num=int(input('\nEnter the number for nth magic number:'))
    while num>9:
        A=0
        while num>0:
            Sum=num%10
            num//=10
        num=Sum
    if num==1:
        print("Magic numbrer")
    else:
        print("Not magic number")
    print('''\nQ 110 Solution\n\n
    num=int(input('\nEnter the number for nth magic number:'))
    while num>9:
        A=0
        while num>0:
            Sum=num%10
            num//=10
        num=Sum
    if num==1:
        print("Magic numbrer")
    else:
        print("Not magic number")''')

Q110_Solution()