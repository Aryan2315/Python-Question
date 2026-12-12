def Q45_Solution():
    print("Q45.Find the smallest number in array")
    Array=[]
    num=int(input("Enter number element in array:"))
    for i in range(num):
        Array.append(int(input(f'Enter {i+1} element of array:')))
    A=Array[0]
    for i in Array:
        if A>i:
            A=i
    print('👌👌 Smallest number in given array:',A)
    
    print('''\n\nQ45 Solution\n
          Array=[]
    num=int(input("Enter number element in array:"))
    for i in range(num):
        Array.append(int(input(f'Enter {i+1} element of array:')))
    A=Array[0]
    for i in Array:
        if A>i:
            A=i
    print('Smallest number in given array:',A)''')
    
Q45_Solution()