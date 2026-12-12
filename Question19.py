def Q19_Solution():
    print("19.Find the nth prime number")
    Num=int(input("Enter You number for nth Prime number:"))
    for i in range(1, Num):        

        for j in range(2, i):

            if i % j == 0:
                break

        else:
            prime=i
    print("Nth prime number:",prime)

    print('''\n\nQ19 Solution\n
          
    Num=int(input("Enter You number for nth Prime number:"))
    for i in range(1, Num):        

        for j in range(2, i):

            if i % j == 0:
                break

        else:
            prime=i
    print('Nth prime number:',prime)\n''')
Q19_Solution()