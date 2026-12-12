def Q62_Solution():
    print("Q62.Create Array where each element is commulative sum")
    Array=[]
    for i in range(int(input("Enter the number of element in array:"))):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    Sum=[]
    A=0
    for i in range(len(Array)-1):
        Sum.append(Array[i]+Array[1+i])
    print("Commulative Sum:",Sum)
    
    print('''\n\nQ62 Solution\n
          Array=[]
    for i in range(int(input("Enter the number of element in array:"))):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    Sum=[]
    A=0
    for i in range(len(Array)-1):
        Sum.append(Array[i]+Array[1+i])
    print("Commulative Sum:",Sum)''')
Q62_Solution()
        