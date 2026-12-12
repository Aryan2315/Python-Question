def Q55_Solution():
    print("Q_55.Rotate array by k steps")
    num=int(input("Enter number of element in the Array:"))
    Array=[]
    
    for i in range(num):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    Num=int(input('\nHow many time you want to rotates to array:'))
    
    for j in range(Num):
        Array[j],Array[-1-j]=Array[-1-j],Array[j] 
    print(f'👌👌 Array after {Num} reverse:',Array)
    
    print('''\n\nQ_55 Solution\n
          num=int(input("Enter number of element in the Array:"))
    Array=[]
    for i in range(num):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    Num=int(input('How many time you want to rotates to array:'))
    for j in range(Num):
        Array[j],Array[-1-j]=Array[-1-j],Array[j] 
        print(f'Array after {j} reverse:',Array)''')
Q55_Solution()