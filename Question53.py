def Q53_Solution():
    print("Q53.Create a new array with largest of first array & smallest of second")
    Array1,Array2=[],[]
    Array=[]
    num1,num2=int(input("Enter number of element in Array1:")),int(input("Enter number of element in Array2:"))
    for i in range(num1):
        Array1.append(int(input(f"Enter {i} of element in Array1:")))
        for i in range(num2):
            Array1.append(int(input(f"Enter {i} of element in Array2:")))
    A,B=Array1[0],Array2[0]
    for i in Array1:
        if A<i:
            A=i
    for j in Array2:
        if B>j:
            B=j
    Array.append(A)
    Array.append(B)
    print(Array)
    
    print('''\n\nQ 53 Solution\n
              Array1,Array2=[],[]
    Array=[]
    num1,num2=int(input("Enter number of element in Array1:")),int(input("Enter number of element in Array2:"))
    for i in range(num1):
        Array1.append(int(input(f"Enter {i} of element in Array1:")))
        for i in range(num2):
            Array1.append(int(input(f"Enter {i} of element in Array2:")))
    A,B=Array1[0],Array2[0]
    for i in Array1:
        if A<i:
            A=i
    for j in Array2:
        if B>j:
            B=j
    Array.append(A)
    Array.append(B)
    print(Array)''')
Q53_Solution()