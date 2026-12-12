def Q111_Solution():
    print('Q 111.Find and print the nth Harshad number')
    num=int(input("Enter n for nth Harshad number:"))
    
    count=0
    n=1
    while n>0:

        A=str(n)
        Sum=0
        for i in A:
            Sum+=int(i)

        if n%Sum==0:
            count+=1

        if count==num:
            print("Nth Harshad number:",n)
            break

        n+=1
    print('''\nQ 111 Solution\n\n
              num=int(input("Enter n for nth Harshad number:"))
    
    count=0
    n=1
    while n>0:

        A=str(n)
        Sum=0
        for i in A:
            Sum+=int(i)
        print("Sum%n",Sum%n)
        if n%Sum==0:
            count+=1

        if count==num:
            print("Nth Harshad number:",n)
            break

        n+=1''')
Q111_Solution()


        