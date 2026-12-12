def Q6_Solution():
    print("6.Add the number seperatly")
    Even_sum=0
    Odd_Sum=0
    Number=list(str(input("Enter the number for even and odd sum seperately:")))
    for i in Number:
        if int(i)%2==0:
            Even_sum+=int(i)
        else:
            Odd_Sum+=int(i)
    print("Even digit sum in number:",Even_sum,"\nOdd digti sum in number")

    print('''\n\nprint("6.Add the number seperatly")
    Even_sum=0
    Odd_Sum=0
    Number=list(str(input("Enter the number for even and odd sum seperately:")))
    for i in Number:
        if int(i)%2==0:
            Even_sum+=int(i)
        else:
            Odd_Sum+=int(i))
    print("Even digit sum in number:",Even_sum,"\nOdd digti sum in number\n\n")''')

Q6_Solution