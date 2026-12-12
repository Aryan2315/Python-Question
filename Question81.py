def Q81_Solution():
    print('Q81.A number is a Pallindrome if it reads the same forwards and backwards')
    num=str(input("\nEnter number to check pallindrome:"))
    num=num[-1::]
    for i in range(int(len(num)/2)):
        if num[i]!=num[-1-i]:
            print("\nNot a prime number:",num)
            break
    else:
        print('\nGiven number is prime number:',num)
    print("""\n\nQ81 Solution\n
              num=str(input("\nEnter number to check pallindrome:"))
    num=num[-1::]
    for i in range(int(len(num)/2)):
        if num[i]!=num[-1-i]:
            print("\nNot a prime number:",num)
            break
    else:
        print('\nGiven number is prime number:',num)""")
Q81_Solution()