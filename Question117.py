def Q117_Solution():
    print('Q117.Check if sum of all array elements is an Armstrong number')
    Array=[]
    for i in range(int(input("Enter number of element in array:"))):
        Array.append(int(input(f"Enter {i} element of Array: ")))
    Element_Sum=[]
    for i in Array:
        J=str(i)
        Sum=0
        for j in J:
            Sum+=int(j)
        Element_Sum.append(Sum**len(J))
    print([1,2,3,4,5] is [1,2,3,4,5])
    if Element_Sum==Array:
        print("Element in array is Armstrong numbers:")
    else:
        print("Elements in array is not Armstrong numders")
    
    print('''\nQ_117 Solution\n\n
    Array=[]
    for i in range(int(input("Enter number of element in array:"))):
        Array.append(int(input(f"Enter {i} element of Array: ")))
    Element_Sum=[]
    for i in Array:
        J=str(i)
        Sum=0
        for j in J:
            Sum+=int(j)
        Element_Sum.append(Sum**len(J))
    print([1,2,3,4,5] is [1,2,3,4,5])
    if Element_Sum==Array:
        print("Element in array is Armstrong numbers:")
    else:
        print("Elements in array is not Armstrong numders")''')
Q117_Solution()