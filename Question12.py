def Q12_Solution():
    print('12.Factorial of any digit in the number')
    Num=int(input("Enter your number to calculate the factorial:"))
    Fact=1
    for i in range(1,Num+1):
        Fact*=i
    print(f'Factorial of {Num} :',Fact)

    print('''\n\nSOLUTION Q11
          print('12.Factorial of any digit in the number')
    Num=int(input("Enter your number to calculate the factorial:"))
    for i in range(Num+1):
        Fact*=i
    print(f'Factorial of {Num} :',Fact)\n''')

Q12_Solution()