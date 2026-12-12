def Q119_Solution():
    print("Q 119.Check if the sum of all elements in array is a strong number")
    def factorial(num):
        if num==1:
            return 1
        return num * factorial(num-1)
    
    Array_sum=[]
    Array=[]
    for i in range(int(input("Enter number of element will be in array:"))):
        Sum=0
        A=int(input(f"Enter {i} element of array:"))
        Array.append(A)
        for j in str(A):
            Sum+=factorial(int(j))
        Array_sum.append(Sum)
    if Array_sum==Array:
        print("All elements in Array are strong element")
    else:
        print("All elements in Array are not strong element")
    print('''\nQ119 Solution\n\n
    def factorial(num):
        if num==1:
            return 1
        return num * factorial(num-1)
    
    Array_sum=[]
    Array=[]
    for i in range(int(input("Enter number of element will be in array:"))):
        Sum=0
        A=int(input(f"Enter {i} element of array:"))
        Array.append(A)
        for j in str(A):
            Sum+=factorial(int(j))
        Array_sum.append(Sum)
    if Array_sum==Array:
        print("All elements in Array are strong element")
    else:
        print("All elements in Array are not strong element")''')
Q119_Solution()