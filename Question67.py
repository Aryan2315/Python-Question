def Q67_Solution():
    print("Q_67.Find the which charcter is the second highest repeated in string")
    string=input("Enter your string:")
    string=list(string)
    Repeated =[]
    for i in string:
        count=0
        for j in string:
            if i==j:
                count+=1
        if [i,count] not in Repeated:
            Repeated.append([i,count])
    print(Repeated)
    
    for i in range(len(Repeated)):
        for j in range(len(Repeated)):
            if int(Repeated[i][1])>int(Repeated[j][1]):
                Repeated[j],Repeated[i]=Repeated[i],Repeated[j]
    for i in range(len(Repeated)):
        if Repeated[1][1]==Repeated[i][1]:        
            print('Second Heighest repeated letter: ',Repeated[i])
        
    print('''\n\nQ_67 Solution\n
          string=input("Enter your string:")
    string=list(string)
    Repeated =[]
    for i in string:
        count=0
        for j in string:
            if i==j:
                count+=1
        if [i,count] not in Repeated:
            Repeated.append([i,count])
    print(Repeated)
    
    for i in range(len(Repeated)):
        for j in range(len(Repeated)):
            if int(Repeated[i][1])>int(Repeated[j][1]):
                Repeated[j],Repeated[i]=Repeated[i],Repeated[j]
    for i in range(len(Repeated)):
        if Repeated[1][1]==Repeated[i][1]:        
            print('Second Heighest repeated letter: ',Repeated[i])''')
Q67_Solution()
                    