def Q36_Solution():
    print('Q_36. Remove duplicates from sorted array')
    NUm=int(input("Enter number of elemnt in array:"))
    array=[]
    for i in range(NUm):
        elemnt=int(input("\nEnter element of list:"))
        array.append(elemnt)
    
    final=[]
    for i in array:
        if i not in final:
            final.append(i)
    
    print("Array after removing duplicates:",final)
    
    print('''\n\nQ_36 Solution\n
          NUm=int(input("Enter number of elemnt in array:"))
    array=[]
    for i in range(NUm):
        elemnt=int(input("\nEnter element of list:"))
        array.append(elemnt)
    
    final=[]
    for i in array:
        if i not in final:
            final.append(i)
    
    print("Array after removing duplicates:",final)''')

Q36_Solution()
    
    