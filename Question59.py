def Q59_Solution():
    print('Q_59.Find out the length of any array without using the len()function')
    Array=[]
    for i in range(int(input("Enter number of element in array:"))):
        Array.append(input(f'Enter {i+1} element of array:'))
    length=1
    for i in Array:
        length+=1
    print("Length of array:",length)
    
    print('''\n\nQ_59 Solution\n
          Array=[]
    for i in range(int(input("Enter number of element in array:"))):
        Array.append(input(f'Enter {i+1} element of array:'))
    length=1
    for i in Array:
        length+=1
    print("Length of array:",length)''')
Q59_Solution()