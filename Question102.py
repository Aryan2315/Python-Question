def Q102_Solution():
    print('Q_102.Print all the Harshad number between m and n')
    num=input('\nEnter number to check, Is the number is Harshad or not:')
    Sum=0
    for i in num:
        Sum+=int(i)
    if int(num)%Sum==0:
        print('\nGiven number is Harshad number')
    else:
        print("\nGiven number is not Harshad number")
    print('''\nQ 102 Solution\n\n

    num=input('Enter number to check, Is the number is Harshad or not:')
    Sum=0
    for i in num:
        Sum+=int(i)
    if int(num)%Sum==0:
        print('Given number is Harshad number')
    else:
        print("Given number is not Harshad number")''')
Q102_Solution()