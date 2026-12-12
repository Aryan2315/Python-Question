def Q73_Solution():
    print('Q73.Find the smalllest pallindrome substring (at least length 2) inside a stirng')
    string=input('Enter your string:')
    string=string.split()
    B=[]
    print(string)
    for i in range(len(string)):
        B.append(list(string[i]))
    print(B)
    pallindrome=[]
    for i in range (len(B)):
        for j in range(int(len(B[i])/2)):
            if B[i][j]!= B[i][-1-j]:
                break
        else:
            pallindrome.append([B[i],len(B[i])])
    res=pallindrome[0][1]
    for i in range(len(pallindrome)):
        if res>pallindrome[i][1]:
            res =pallindrome[i]
    print('Largest pallindrome in string:',res)
    
    print('''\n\nQ_72 Solution\n
          string=input('Enter your string:')
    string=string.split()
    B=[]
    print(string)
    for i in range(len(string)):
        B.append(list(string[i]))
    print(B)
    pallindrome=[]
    for i in range (len(B)):
        for j in range(int(len(B[i])/2)):
            if B[i][j]!= B[i][-1-j]:
                break
        else:
            pallindrome.append([B[i],len(B[i])])
    res=pallindrome[0][1]
    for i in range(len(pallindrome)):
        if res<pallindrome[i][1]:
            res =pallindrome[i]
    print('Largest pallindrome in string:',res)''')
Q73_Solution()