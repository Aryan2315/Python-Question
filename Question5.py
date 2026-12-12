def Q5_Solution():
    print('''\n\n5.Multiply even and odd number seperatly
    Number=list(str(input("Enter a number for multiplation of even number and odd number seperatly:")))
    Even_multiply=1
    odd_multiply=1
    for i in Number:
        if int(i)%2==0:
            Even_multiply*=int(i)
        else:
            odd_multiply*=int(i)
    print("ODD MULTIPLE OF YOUR NUMBER:",odd_multiply,'\nEVEN MULTIPLE OF YOUR NUMBER:',Even_multiply)''')
def Q5_Output():
    
    Number=list(str(input("Enter a number for multiplation of even number and odd number seperatly:\n\n")))
    Even_multiply=1
    odd_multiply=1
    for i in Number:
        A=int(i)
        if int(i)%2==0:
            Even_multiply*=A
        else:
            odd_multiply*=A
    print("ODD MULTIPLE OF YOUR NUMBER:",odd_multiply,'\nEVEN MULTIPLE OF YOUR NUMBER:',Even_multiply)
Q5_Output()
Q5_Solution()