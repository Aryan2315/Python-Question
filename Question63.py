def Q63_Solution():
    print("Q 63.Print all the pair element whose sum is equal to targeted value")
    Array=[1,2,3,4,5]
    for i in range(int(input("Enter the number of element in array:"))):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    Targeted_Sum=int(input("Enter value to identify the sum pair:"))
    Pair=[]
    for i in Array:
        Sum=0
        New_Pair=[]
        for j in range(len(Array)):
            if Array[j]+i==Targeted_Sum:
                Pair.append([Array[j],i])
    print(Pair)
    
    print('''\n\nQ63 Solution\n
          Array=[1,2,3,4,5]
    for i in range(int(input("Enter the number of element in array:"))):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    Targeted_Sum=5          #int(input("Enter value to identify the sum pair:"))
    Pair=[]
    for i in Array:
        Sum=0
        New_Pair=[]
        for j in range(len(Array)):
            if Array[j]+i==Targeted_Sum:
                Pair.append([Array[j],i])
    print(Pair)''')

Q63_Solution()