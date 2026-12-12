def Q51_Solution():
    print('Q_51.Merge even number from two arrays,then reverse')
    Array,Array1,Even=[],[],[]
    num1,num2=int(input("Enter Number of element present in array1:")),int(input("Enter Number of element present in array2:"))
    for i in range(num1):
        Array.append(int(input(f"Enter {i} element of Array1:")))
    print("")
    for i in range(num2):
        Array.append(int(input(f"Enter {i} element of Array2:")))
    for i in Array:
        if i%2==0:
            Even.append(i)
    for i in Array1:
        if i%2==0:
            Even.append(i)    
    print('Reverse of that array which contains even number:',Even[::-1])
    print("""\n\nQ51 Solution\n
          Array,Array1,Even=[],[],[]
    num1,num2=int(input("Enter Number of element present in array1:")),int(input("Enter Number of element present in array2:"))
    for i in range(num1):
        Array.append(int(input(f"Enter {i} element of Array1:")))
    print("")
    for i in range(num2):
        Array.append(int(input(f"Enter {j} element of Array2:")))
    for i in Array:
        if i%2==0:
            Even.append(i)
    for i in Array1:
        if i%2==0:
            Even.append(i)    
    print('Reverse of that array which contains even number:',Even[::-1])""")
Q51_Solution()