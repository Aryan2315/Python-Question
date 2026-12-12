def Q33_Solution():
    print('33.Count how many times any number is repeated in array')
    a=[]
    element=int(input("\nEnter number of element in the list:"))
    for i in range(element):
        a.append(input(f' Element,{i+1}:'))
    repeated=[]
    for i in range(len(a)-1):
        repeat=0
        for j in a :
            if a[i]==j:
                repeat+=1
        repeated.append(f'{a[i]}, repeated {repeat} times')
    print("Repeated element")
    for k in set(repeated):
        print(k)
    print("""\n\nQ33 Solution\n
           a=[]
    element=int(input("\nEnter number of element in the list:"))
    for i in range(element):
        a.append(input(f' Element,{i+1}:'))
    repeated=[]
    for i in range(len(a)-1):
        repeat=0
        for j in a :
            if a[i]==j:
                repeat+=1
        repeated.append(f'{a[i]}, repeated {repeat} times')
    print("Repeated element")
    for k in set(repeated):
        print(k)""")

    
Q33_Solution()