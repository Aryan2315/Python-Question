def Q113_Solution():
    print('Q_113.Genetate a series of factorials up to n terms.')
    num=int(input("Enter n for nth terms factorial:"))
    
    for i in range(1,num+1):
        fact=1
        for j in range(1,i+1):
            fact*=j
        print(f'Factorail of {i}:{fact}')
    print('''\nQ113 Solution\n\n
    num=int(input("Enter n for nth terms factorial:"))
    
    for i in range(1,num+1):
        fact=1
        for j in range(1,i+1):
            fact*=j
        print(f'Factorail of {i}:{fact}')''')
Q113_Solution()