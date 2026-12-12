def Q83_Solution():
    print("Q83.A number is Perfect if the sum of all its factors (excluding itself) equals the number\n")
    num=int(input("\nEnter number to check is the number is perfect or not:"))
    Sum=0
    Fctr=[]
    for i in range(1,num):
        if num%i==0:
            Fctr.append(i)
            Sum+=i
    print(Fctr,Sum)
    if Sum==num:
        print("Given number is Perfect number")
    else:
        print("Given number is not Perfect number")
    
    print('''\n\nQ83 Solution\n
              num=int(input("\nEnter number to check is the number is perfect or not:"))
    Sum=0
    Fctr=[]
    for i in range(1,num):
        if num%i==0:
            Fctr.append(i)
            Sum+=i
    print(Fctr,Sum)
    if Sum==num:
        print("Given number is Perfect number")
    else:
        print("Given number is not Perfect number")''')
Q83_Solution()