def Q105_Solution():
    print('Q_105.Find and print nth Twisted prime number')
    num=int(input("Enter your number to check is the number is twisted prime:"))
    A=str(num)
    A=int(A[-1::-1])
    print(A)
    for i,j in zip(range (2,num),range (2,A)):
        if num%i==0 or A%j==0:
            print('Given number is not twisted prime number')
            break
    else:
        print("Given number is Twisted prime number")
            
    print("""\nQ_1-5 Solution\n\n
    num=int(input("Enter your number to check is the number is twisted prime:"))
    A=str(num)
    A=int(A[-1::-1])
    print(A)
    for i,j in zip(range (2,num),range (2,A)):
        if num%i==0 or A%j==0:
            print('Given number is not twisted prime number')
            break
    else:
        print("Given number is Twisted prime number")""")
Q105_Solution()