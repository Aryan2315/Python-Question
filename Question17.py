def Q17_Solution():
    print("17.Raise only even digit to power of digit count and sum\n")
    Num=input("Enter you NUmber:")
    A=len(Num)
    Sum=0
    for i in Num:
        if int(i)%2==0:
            Sum+=int(i)**A
    print("Sum of even digit to power of digit count:",Sum)

    print('''\n\nQ17 solution\n
          
    Num=input("Enter you NUmber:")
    A=len(Num)
    Sum=0
    for i in Num:
        if int(i)%2==0:
            Sum+=int(i)**A
    print("Sum of even digit to power of digit count:",Sum)\n ''')
Q17_Solution()