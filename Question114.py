def Q114_Solution():
    print('114.Generate a collatz sequence starting from a number until it reaches 1')
    num=int(input("Enter your number:"))
    seq=[]
    while num!=1:

        if num%2==0:
            num//=2
        else:
            num=num*3+1
        seq.append(num)

    print("Collatz sequence:",seq)

    print('''\nQ114 Solution\n\n
    num=int(input("Enter your number:"))
    seq=[]
    while num!=1:

        if num%2==0:
            num//=2
        else:
            num=num*3+1
        seq.append(num)

    print("Collatz sequence:",seq)''')
Q114_Solution()