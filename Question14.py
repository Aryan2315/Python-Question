def Q14_Solution():
    print("14.Find factorial of even digits only in the number")
    number=list(str(input("Enter your Number to calculate the sum of digit factorial:")))
    Sum=0
    for i in number:
        
        if int(i)%2==0 and int(i)!=1:
            fact=1
            for  j in range(1,int(i)+1):
                fact*=int(j)
                

            print(f"Factorial of {i}",fact)
            Sum+=fact
    print('😎 Sum of factorial of digits:',Sum)
    print('''\n\nQ14 Solution\n
          number=list(str(input("Enter your Number to calculate the sum of digit factorial:")))
    Sum=0
    for i in number:
        
        if int(i)%2==0 and int(i)!=1:
            fact=1
            for  j in range(1,int(i)+1):
                fact*=int(j)
                

            print(f"Factorial of {i}",fact)
            Sum+=fact
    print('😎 Sum of factorial of digits:',Sum)''')
Q14_Solution()