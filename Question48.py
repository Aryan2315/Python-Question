def Q48_Solution():
    print('48.Product of largest and smallest number')
    Array=[]
    num=int(input('Enter number of element in array:'))
    for i in range(num):
        Array.append(int(input(f"Enter {i} element of array:")))
    Largest=Array[0]
    Smallest=Array[0]
    for i in Array:
        if i>Largest :
            Largest=i
        if  i<Smallest:
            Smallest=i
    print(f'Largest Number:{Largest},Smallest Number:{Smallest}')
    print(f'Product of number:{Largest*Smallest}')
    print("""\n\nQ48 Solution\n
              Array=[]
    num=int(input('Enter number of element in array:'))
    for i in range(num):
        Array.append(int(input(f"Enter {i} element of array:")))
    Largest=Array[0]
    Smallest=Array[0]
    for i in Array:
        if i>Largest :
            Largest=i
        if  i<Smallest:
            Smallest=i
    print(f'Largest Number:{Largest},Smallest Number:{Smallest}')
    print(f'Product of number:{Largest*Smallest}')""")
Q48_Solution()