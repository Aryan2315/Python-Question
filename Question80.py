def Q80_Solution():
    print('''Q 80.A number is a Mega prime if the number itself is prime and all of its digit
          are also prime(2,3,5, or 7)''')
    
    num=int(input("Enter your number to check is the number is Mega Prime:"))
    for i in range(2,num):
        if num%i==0:
            print("Given number is not prime number")
            break
    else:
        print("Given number is prime number")
        
        num=list(str(num))
        for i in num:
            for j in range(2,int(i)):
                if int(i)%j==0:
                    print('Given number is prime but not Mega Prime')
                    break
            else:
                print('Given number is Mega prime nuber')
    print("""    num=int(input("Enter your number to check is the number is Mega Prime:"))
    for i in range(2,num):
        if num%i==0:
            print("Given number is not prime number")
            break
    else:
        print("Given number is prime number")
        
        num=list(str(num))
        for i in num:
            for j in range(2,int(i)):
                if int(i)%j==0:
                    print('Given number is prime but not Mega Prime')
                    break
            else:
                print('Given number is Mega prime nuber')""")
Q80_Solution()