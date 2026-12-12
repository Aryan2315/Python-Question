def Q21_Solution():
    print('21 Find the nth fibonacci number')
    Num=int(input("Enter the number for last fibonacci number from series:"))
    a=0
    b=1
    for i in range(Num+1):
        print("Fibonacci Series:",a)
        a,b= b,b+a
    print('''\n\nQ21 Solution\n
              Num=int(input("Enter the number for last fibonacci number from series:"))
    a=0
    b=1
    for i in range(Num+1):
        print("Fibonacci Series:",a)
        a,b= b,b+a''')
        
Q21_Solution()
