def Q37_Solution():
    print("Q_37.Print those repeated element which is all even index only")
    Num=int(input("Enter number of element in array:"))
    Array=[]
    for i in range(Num):
        element=int(input(f"Enter {i} element of array:"))
        Array.append(element)
    result=[]
    for i in range(len(Array)):
        if i%2==0 and Array.count(Array[i])>1 and Array[i] not in result:
            result.append(Array[i])
    print('Repeated element at even index:',result)
    
    print('''\n\nQ37 Solution\n
          Num=int(input("Enter number of element in array:"))
    Array=[]
    for i in range(Num):
        element=int(input(f"Enter {i} element of array:"))
        Array.append(element)
    result=[]
    for i in range(len(Array)):
        if i%2==0 and Array.count(Array[i])>1 and Array[i] not in result:
            result.append(Array[i])
    print('Repeated element at even index:',result)''')
Q37_Solution()