def Q61_Solution():
    print('Q_61.findout the maximum product of any two number')
    Array=[]
    for i in range(int(input("Enter number of element:"))):
       Array.append(int(input(f"Enter {i+1} element:")))
    Product=min(Array)
    for i in Array:
        for j in Array:
            if i*j>=Product:
                Product=i*j
                Element=(i,j)
    print(f"😎😎 Maximum Product of two number form array of these number {Element}:{Product} ")
    
    print("""\n\nQ_61 Solution\n
          Array=[]
    for i in range(int(input("Enter number of element:"))):
       Array.append(int(input(f"Enter {i+1} element:")))
    Product=min(Array)
    for i in Array:
        for j in Array:
            if i*j>=Product:
                Product=i*j
                Element=(i,j)
    print(f"Maximum Product of two number form array of these number {Element}:{Product} ")""")
Q61_Solution()
        