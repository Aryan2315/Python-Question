def Q40_Solution():
    print("Q_40.Sort only positive while keeping the position of negative number in array")
    Array=[]
    num=int(input("Enter number of element:"))
    for i in range(num):
        A=int(input("Enter {i} element of array:"))
        Array.append(A)
    res=[]
    for i in Array:
        if i>=0:
            res.append(i)
    for i in range (len(res)):
        for j in range (0,len(res)-i-1):
            if res[j]>res[j+1]:
                res[j],res[j+1]=res[j+1],res[j]
    
    pos=0
    for i in range(len(Array)):
        if Array[i]>=0:
            Array[i]=res[0]
            pos+=1
    print('👌👌 Array after sorting to postive element:',Array)
    
    print("""\n\nQ_40 SOlution\n
          Array=[]
    num=int(input("Enter number of element:"))
    for i in range(num):
        A=int(input("Enter {i} element of array:"))
        Array.append(A)
    res=[]
    for i in Array:
        if i>=0:
            res.append(i)
    for i in range (len(res)):
        for j in range (0,len(res)-i-1):
            if res[j]>res[j+1]:
                res[j],res[j+1]=res[j+1],res[j]
    
    pos=0
    for i in range(len(Array)):
        if Array[i]>=0:
            Array[i]=res[0]
            pos+=1
    print('👌👌 Array after sorting to postive element:',Array)""")
Q40_Solution()