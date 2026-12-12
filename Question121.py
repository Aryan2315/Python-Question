def Q121_Solution():
    print('Q121.Check if the sum of all array elements is a prime number')
    Sum=0
    for i in range(int(input("Enter number for howm mwny element will bw in array:"))):
        A=int(input(f"Enter {i} element of array:"))
        Sum+=A
    for i in range(2,Sum):
        if Sum%i==0:
            print("Sum of all element of Array is not Prime number:",Sum)
            break
    else:
        print("Sum of all element is Prime number:",Sum)

    print("""\nQ121_Solution\n\n
    Sum=0
    for i in range(int(input("Enter number for howm mwny element will bw in array:"))):
        A=int(input(f"Enter {i} element of array:"))
        Sum+=A
    for i in range(2,Sum):
        if Sum%i==0:
            print("Sum of all element of Array is not Prime number:",Sum)
            break
    else:
        print("Sum of all element is Prime number:",Sum)""")
Q121_Solution()