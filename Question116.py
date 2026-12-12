def Q116_Solution():
    print('Q_116.Generates the first n terms of the Tribonacci sequence \n(like Fibonacci but each term is the sum of the previous three)')
    num=int(input("Enter n for Tribonacci series"))
    a=0
    b=1
    c=1
    print(a)
    print(b)
    print(c)
    for i in range(num-3):
        d=a+b+c
        a,b,c=b,c,d
        print(d)
    print('''\nQ116 Solution\n\n
    num=int(input("Enter n for Tribonacci series"))
    a=0
    b=1
    c=1
    print(a)
    print(b)
    print(c)
    for i in range(num-3):
        d=a+b+c
        a,b,c=b,c,d
        print(d)''')
Q116_Solution()