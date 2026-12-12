def Q13_Solution():
    print("13.Add factorial of digit")
    number=list(str(input("Enter your Number to calculate the sum of digit factorial:")))
    fact=1
    Sum=0
    for i in number:
        for  j in range(1,int(i)):
            fact*=int(j)

        Sum+=fact
    print('😎 Sum of factorial of digits:',Sum)

    print('''\n\nQ13 Solution\n
          print("13.Add factorial of digit")
    number=list(str(input("Enter your Number to calculate the sum of digit factorial:")))
    fact=1
    Sum=0
    for i in number
        for  j in range(1,int(i)):
            fact*=int(j)
        Sum+=fact
    print('😎Sum of factorial of digits:',Sum)\n''')
Q13_Solution()