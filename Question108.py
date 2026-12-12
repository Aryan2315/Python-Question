def Q108_Solution():
    print("108.Find and print the nth Sunny number")
    num=1+int(input("Enter your number to check that, Is the number is Sunny or not:"))
    factor=[]
    i=2
    while i<=num:
        if num%i==0:
            factor.append(i)
            num=num//i
        else:
            i+=1
    print(factor)
    for i in factor:
        if factor.count(i)%2!=0:
            print("Given number is not sunny number")
            break
    else:
        print("Given number is Sunny NUmber")

    print('''\nQ 108 Soluthion\n\n
    num=1+int(input("Enter your number to check that, Is the number is Sunny or not:"))
    factor=[]
    i=2
    while i<=num:
        if num%i==0:
            factor.append(i)
            num=num//i
        else:
            i+=1
    print(factor)
    for i in factor:
        if factor.count(i)%2!=0:
            print("Given number is not sunny number")
            break
    else:
        print("Given number is Sunny NUmber")''')
Q108_Solution()