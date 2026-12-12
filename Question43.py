def Q43_Solution():
    print("Q43.Find nth largest number")
    Num=int(input("Enter number of element in array:"))
    Array=[]
    for i in range(Num):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    for i in range(len(Array)):
        for j in range(0, len(Array) - 1 - i):
            if Array[j] > Array[j + 1]:
                Array[j], Array[j + 1] = Array[j + 1], Array[j]
    
    N_element=int(input("Enter nth largest element of array:"))
    print(f'😎😎 Your {N_element} largest element in given array:',Array[-1*N_element])
    
    print('''\n\nQ43 Solution\n
          Num=int(input("Enter number of element in array:"))
    Array=[]
    for i in range(Num):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    for i in range(len(Array)):
        for j in range(0, len(Array) - 1 - i):
            if Array[j] > Array[j + 1]:
                Array[j], Array[j + 1] = Array[j + 1], Array[j]
    
    N_element=int(input("Enter nth largest element of array:"))
    print(f'Your {N_element} largest element in given array:',Array[-1*N_element])''')
Q43_Solution()