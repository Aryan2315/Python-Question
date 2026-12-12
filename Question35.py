def Q35_Solution():
    print('35.Remove most frequent element from array')
    Num=int(input("Enter number your elemnt:"))

    array=[]
    for i in range(Num):
        N=int(input("Enter elemnt of array/list: "))
        array.append(N)
    
    A=array[0]
    for i in array:
        if array.count(i)>=2:
            while i in array:
                array.remove(i)
            
    print(array)

    print('''\n\nQ_35 Solution\n" \
    Num=int(input("Enter number your elemnt:"))

    array=[]
    for i in range(Num):
        N=int(input("Enter elemnt of array/list: "))
        array.append(N)
    
    A=array[0]
    for i in array:
        if array.count(i)>=2:
            while i in array:
                array.remove(i)
            
    print(array)"''')
Q35_Solution()
