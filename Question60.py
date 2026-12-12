def Q60_Solution():
    print("Q_60.Count all the element in array without using len() and count()")
    
    Array=[]
    for i in range(int(input("Enter number of elemnt i array:"))):
        Array.append(input(f"Enter {i+1} element of array:"))
    Num=1
    for i in Array:
        Num+=1
    print("Length of the array:",Num)
    
    print("""\n\nQ_60 Solution\n
          Array=[]
    for i in range(int(input("Enter number of elemnt i array:"))):
        Array.append(input(f"Enter {i+1} element of array:"))
    Num=1
    for i in Array:
        Num+=1
    print("Length of the array:",Num)""")
Q60_Solution()