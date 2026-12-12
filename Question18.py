def Q18_Solution():
    print('18.Raise only odd digit to power of digit count and sum')
    Num=input("Enter you NUmber:")
    A=len(Num)
    Sum=0
    for i in Num:
        if int(i)%2!=0:
            Sum+=int(i)**A
    print("Sum of odd digit to power of digit count:",Sum)
    
    print('''\n\nQ18 Solution\n
    Num=input("Enter you NUmber:")
    A=len(Num)
    Sum=0
    for i in Num:
        if int(i)%2!=0:
            Sum+=int(i)**A
    print("Sum of odd digit to power of digit count:",Sum)''')

Q18_Solution()