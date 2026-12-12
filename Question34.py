def Q34_Solution():
    
    print('Q 34.Remove all the repeated element from array')
    Num=int(input('Number of element in array/list:'))
    Array=[]
    for i in range(Num):
        element=int(input("Enter element in list:"))
        Array.append(element)
    result=[]
    for i in Array:
         if i not in result:
              result.append(i)
    print("✅✅ Duplicate element removed:",result)

    print('''\n\nQ 34 Solution\n
          Num=int(input('Number of element in array/list:'))
    Array=[]
    for i in range(Num):
        element=int(input("Enter element in list:"))
        Array.append(element)
    result=[]
    for i in Array:
         if i not in result:
              result.append(i)
    print("✅✅ Duplicate element removed:",result)''')
Q34_Solution()
