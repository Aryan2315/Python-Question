def Q20_Solution():
    print("20.Given a number, Find the next prime after it")
    Num=int(input("Enter your number:"))
    i=1
    while True:
        Num+=1
        while i<=Num:
            if Num%i==0:
                break
            else:
                print(Num)
    print('''Num=int(input("Enter your number:"))
    i=1
    while True:
        Num+=1
        while i<=Num:
            if Num%i==0:
                break
            else:
                print(Num)''')
Q20_Solution()