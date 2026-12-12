def Q44_Solution():
    print('Q_44.Find the largest even number')
    Array=[]
    Num=int(input("Enter number of element in array:"))
    for i in range(Num):
        Array.append(int(input(f'Enter {i+1} element in array')))
    even=[]
    for i in Array:
        if i%2==0:
            even.append(i)     
    for i in range(len(even)):
        for j in range(0,len(even)-i-1):
            if even[j]>even[j+1]:
                even[j],even[j+1]=even[j+1],even[j]
    print('Largest even number in your array:',even[-1])
    
    print('''\n\nQ44_Solution\n
              Array=[]
    Num=int(input("Enter number of element in array:"))
    for i in range(Num):
        Array.append(int(input(f'Enter {i+1} element in array')))
    even=[]
    for i in Array:
        if i%2==0:
            even.append(i)     
    for i in range(len(even)):
        for j in range(0,len(even)-i-1):
            if even[j]>even[j+1]:
                even[j],even[j+1]=even[j+1],even[j]
    print('Largest even number in your array:',even[-1])''')
Q44_Solution()