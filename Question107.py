def Q107_Solution():
    print('Q 107.Find and print the nth pallindrome number')
    num=int(input("Enter the number for nth prime number:"))
    n=10
    count=0

    while True:
        n+=1
   
        if str(n)==str(n)[::-1]:
            count+=1
            if count==num:
                print("Nth pallindrome nuber:",n)
                break

    print("""\nQ 107 Solution\n\n
    num=int(input("Enter the number for nth prime number:"))
    n=10
    count=0

    while True:
        n+=1
   
        if str(n)==str(n)[::-1]:
            count+=1
            if count==num:
                    print("Nth pallindrome nuber:",n)
                break
""")
Q107_Solution()