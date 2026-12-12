def Q1_Output():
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

    print("Prime numbers in your given range:", Prime)



def Q1_Solution():
    print("""\n\nPrime = []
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

    print("Prime numbers in your given range:", Prime)""")

Q1_Output()
Q1_Solution()