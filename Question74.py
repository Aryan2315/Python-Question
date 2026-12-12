def Q74_Solution():
    print('Q74.Reverse each word in a string individually, but keep word order exact')
    string='Asdf kkjhg eruifh uiehl'
    string=string.split()
    new_string=[]
    A=[]
    for i in string:
        new_string.append(list(i))
    for i in range(len(new_string)):
        for j in range(int(len(new_string[i])/2)):
            new_string[i][j],new_string[i][-1-j]=new_string[i][-1-j],new_string[i][j]
    for j in new_string:
        A.append("".join(j))
    print("Reverse of your given string's word while keeping the index of word as it is:",' '.join(A))
    
    print("""\n\nQ74 Solution\n
    string='Asdf kkjhg eruifh uiehl'
    string=string.split()
    new_string=[]
    A=[]
    for i in string:
        new_string.append(list(i))
    for i in range(len(new_string)):
        for j in range(int(len(new_string[i])/2)):
            new_string[i][j],new_string[i][-1-j]=new_string[i][-1-j],new_string[i][j]
    for j in new_string:
        A.append("".join(j))
    print("Reverse of your given string's word while keeping the index of word as it is:",' '.join(A))""")
Q74_Solution()