def Q41_Solution():
    print("Q_41.Sort only even number while keeping the position of odd number in array")
    Array=[]
    Num=int(input("Enter number of element in Array:"))
    for i in range(Num):
        Array.append(int(input(f"Enter {i} element of Aray:")))
    res=[]
    for i in Array:
        if i%2==0:
            res.append(i)
    print(res)
    for i in range(len(res)):
        for j in range(0,len(res)-i-1):
            if res[j]>res[j+1]:
                res[j+1],res[j]=res[j],res[j+1]    
    print(res)
    print(len(res))
    pos=0
    for i in range(len(Array)):
        if Array[i]%2==0:
            Array[i]=res[pos]
            pos+=1
    print('Array after sorting to even number only:',Array)
 
    print('''\n\nQn_41 Solution\n
          Array=[]
    Num=int(input("Enter number of element in Array:"))
    for i in range(Num):
        Array.append(int(input(f"Enter {i} element of Aray:")))
    res=[]
    for i in Array:
        if i%2==0:
            res.append(i)
    print(res)
    for i in range(len(res)):
        for j in range(0,len(res)-i-1):
            if res[j]>res[j+1]:
                res[j+1],res[j]=res[j],res[j+1]    
    print(res)
    print(len(res))
    pos=0
    for i in range(len(Array)):
        if Array[i]%2==0:
            Array[i]=res[pos]
            pos+=1
    print('Array after sorting to even number only:',Array)''')

     
Q41_Solution()