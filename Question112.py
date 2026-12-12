def Q112_Solution():
    print('Q_112.Find and print the nth Neon number')
    num=int(input("Enter n for nth Neon number:"))
    count=0
    n=1
    while n>0:
        Sqr=str(n**2)
        Sum=0
        for i in Sqr:
            Sum+=int(i)
        if Sum==n:
            count+=1
            if count==num:
                print("Nth Evil Number:",n)
                break
        n+=1

    print('''\nQ 112 Solution\n\n
    num=int(input("Enter n for nth Neon number:"))
    count=0
    n=1
    while n>0:
        Sqr=str(n**2)
        Sum=0
        for i in Sqr:
            Sum+=int(i)
        if Sum==n:
            count+=1
            if count==num:
                print("Nth Evil Number:",n)
                break
        n+=1''')
Q112_Solution()