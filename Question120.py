def Q120_Solution():
    print('Q120.Check if the sum of all odd elements is an Armstrong')
    Array=[]
    Array_Sum=[]
    for i in range(int(input("Enter number for how many will be in array:"))):
        B=int(input(f"Enter {i} element of array:"))
        Array.append(B)
        Sum=0
    for j in range(1,len(Array),2):
        Sum=0
        for k in str(j):
            Sum+=int(k)
        Array_Sum.append(Sum)
    for l,m in zip(range(1,len(Array),2),Array_Sum):
        if m==Array[l]:
            print("Odd element of array is Armstrong number:",m)
    else:
        print("Odd element of array is not Armstrong number:")

    print('''\nQ120 Solution\n\n
    Array=[]
    Array_Sum=[]
    for i in range(int(input("Enter number for how many will be in array:"))):
        B=int(input(f"Enter {i} element of array:"))
        Array.append(B)
        Sum=0
    for j in range(1,len(Array),2):
        Sum=0
        for k in str(j):
            Sum+=int(k)
        Array_Sum.append(Sum)
    for l,m in zip(range(1,len(Array),2),Array_Sum):
        if m==Array[l]:
            print("Odd element of array is Armstrong number:",m)
    else:
        print("Odd element of array is not Armstrong number:")''')
Q120_Solution()