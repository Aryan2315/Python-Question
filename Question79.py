def Q79_Solution():
    print('''Q79.A Number is called a Twisted prime if it is prime,and when its 
          digits are reversed,the reversed Number is also prime\n''')
    Num=int(input("Enter your Num:"))
    for i in range(2,Num):
        if Num%i==0:
            A='Given Number is not prime\n'
            print(A)
            break
    else:
        A="Given Number is prime Number\n"
        print(A)
        Num=str(Num)
        Num=int(Num[-1::])
        for i in range(2,Num):
            if Num%i==0:
                print("Given Number is not Twisted prime")
                break
        else:
            print("Given Number is Twisted prime")
            
    print("""\n\nQ79 solution\n
    Num=int(input("Enter your Num:"))
    for i in range(2,Num):
        if Num%i==0:
            A='Given Number is not prime\n'
            print(A)
            break
    else:
        A="Given Number is prime Number\n"
        print(A)
        Num=str(Num)
        Num=int(Num[-1::])
        for i in range(2,Num):
            if Num%i==0:
                print("Given Number is not Twisted prime")
                break
        else:
            print("Given Number is Twisted prime")""")
Q79_Solution()