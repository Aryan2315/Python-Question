def Q22_Solution():
    print("\n22.Check is any number belongs to fibonacci or not")
    Num=int(input("Enter a number for fibonacci series:"))
    Check=int(input("Enter that number which you want to check that is it belongs to fibonacci or not:"))
    fibo=[]
    a=0
    b=1
    for i in range(Num):
        fibo.append(a)
        a,b=b,b+a
    if Check in fibo:
        print(f"✅✅ Yes! {Check} belongs to fibonacci series")
        print(fibo)
    else:
        print(f"❌❌ Not! {Check} belongs to fibonacci series")
        print(fibo)

    print('''\n\nQ22 Solution\n" \
    Num=int(input("Enter a number for fibonacci series:"))
    Check=int(input("Enter that number which you want to check that is it belongs to fibonacci or not:"))
    fibo=[]
    a=0
    b=1
    for i in range(Num):
        fibo.append(a)
        a,b=b,b+a
    if Check in fibo:
        print(f"✅✅ Yes! {Check} belongs to fibonacci series")
        print(fibo)
    else:
        print(f"❌❌ Not! {Check} belongs to fibonacci series")
        print(fibo)\n''')
Q22_Solution()