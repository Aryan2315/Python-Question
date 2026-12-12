def Q2_Solution ():
     print("2.product all prime between m and m ")
     Prime = []

     print("Find the prime number between m and n")
     m=int(input("Enter the value for initialisation:"))
     n=int(input("Enter the value for End of range:"))

     for i in range(m, n):

        if i > 1:

            for j in range(2, i):

                if i % j == 0:
                    break

            else:
                Prime.append(i)
     Product=1
     for i in Prime:
         Product*=i
     print("Product of Prime number b/w m and n:",Product)
     print("Prime number for your range:",Prime)

     def Solution():
         print('''print("2.product all prime between m and m ")
     Prime = []

     print("Find the prime number between m and n")
     m=int(input("Enter the value for initialisation:"))
     n=int(input("Enter the value for End of range:"))

     for i in range(m, n):

        if i > 1:

            for j in range(2, i):

                if i % j == 0:
                    break

            else:
                Prime.append(i)
     Product=1
     for i in Prime:
         Product*=i
     print("Product of Prime number b/w m and n:",Product)
     print("Prime number for your range:",Prime)''')
     Solution()
         
Q2_Solution()