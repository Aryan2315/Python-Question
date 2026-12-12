def Q38_Solution():
    print('Q38.Merge two elemnt and remove duplicates')
    Num1=int(input("Enter number of element of First Array:"))
    Num2=int(input("Enter number of element of First Array:"))
    Array1,Array2=[],[]
    for i in range(Num1):
        A = int(input("Enter {i} element of first array:"))
        Array1.append(A)        
    for i in range(Num2):
        B = int(input(f"Enter {i} element of second array:"))
        Array1.append(B)        
    Final_Array=Array1+Array2
    result=[]
    for i in Final_Array:
        if i not in result:
            result.append(i)
    Final_Array=result
    print('All duplicate removed after merging:',Final_Array)
    
    print('''\n\nQ38 Solution\n
          um1=int(input("Enter number of element of First Array:"))
    Num2=int(input("Enter number of element of First Array:"))
    Array1,Array2=[],[]
    for i in range(Num1):
        A = int(input("Enter element of first array:"))
        Array1.append(A)        
    for i in range(Num2):
        B = int(input("Enter element of second array:"))
        Array1.append(B)        
    Final_Array=Array1+Array2
    result=[]
    for i in Final_Array:
        if i not in result:
            result.append(i)
    Final_Array=result
    print('All duplicate removed after merging:',Final_Array)''')
    
Q38_Solution()