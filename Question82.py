def Q82_Solution():
    print('Q82.A number is a SPY number if sum of digit and Product of digit both are equal')
    num=input("\nEnter your number to check is it spy number:")
    sum=0
    product=1
    for i in num:
        sum+=int(i)
        product*=int(i)
    if product == sum:
        print("Given number is spy number")
    else:
        print("Given number is not spy number")

    print('''\n\nQ82 solution\n
    num=input("\nEnter your number to check is it spy number:")
    sum=0
    product=1
    for i in num:
        sum+=int(i)
        product*=int(i)
    if product == sum:
        print("Given number is spy number")
    else:
        print("Given number is not spy number")''')
Q82_Solution()