def Q39_Solution():
    print('Q 39.Find sum all the duplicates value')
    Num=int(input("Enter number of element in list:"))
    lst=[]
    for i in range(Num):
        A=int(input(f"Enter {i} element in list:"))
        lst.append(A)
    result=[]
    for i in lst:
        if lst.count(i)>=2:
                result.append(i)
    print('Sum of all duplicates:',sum(result))
    print('''\n\nQ 39 Solution\n
          Num=int(input("Enter number of element in list:"))
    lst=[]
    for i in range(Num):
        A=int(input(f"Enter {i} element in list:"))
        lst.append(A)
    result=[]
    for i in lst:
        if lst.count(i)>=2:
                result.append(i)
    print('Sum of all duplicates:',sum(result))''')
Q39_Solution()