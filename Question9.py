def Q9_Solution():
    print("9.Add only even digit of number")
    Number=list(str(input("Enter Your Number:")))
    Sum=0
    for i in Number:
        if int(i)%2==0:
            Sum+=int(i)
        else:
            continue
    print("Sum of even numbers:",Sum)

    print("""\n\n Solution\n")
    Number=list(str(input("Enter Your Number:")))
    Sum=0
    for i in Number:
        if int(i)%2==0:
            Sum+=int(i)
        else:
            continue
    print("Sum of even numbers:",Sum)\n\n""")
Q9_Solution()