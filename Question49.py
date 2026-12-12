def Q49_Solution():
    print("Q_49.Average of smallest and largest number")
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
    print(f'Average of smallest and largest element:{(Largest+Smallest)/2}')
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
    print(f'Product of number:{(Largest*Smallest)/2}')""")