def Q15_Solution():
    print("15.Find odd digit factorial of number and add them\n")
    

    Num = input("Enter your number: ")
    Sum = 0

    for i in Num:
        digit = int(i)

        if digit % 2 != 0:
            fact = 1

            for j in range(1, digit + 1):
                fact *= j

            print(f"Factorial of {digit} = {fact}")
            Sum += fact

    print("😎😎 Sum of odd digit factorials:", Sum)

    print("""\n\n 15th Solution\n" \
    "   print("15. Find odd digit factorial of number and add them\n")

Num = input("Enter your number: ")
Sum = 0

for i in Num:
    digit = int(i)

    if digit % 2 != 0:
        fact = 1

        for j in range(1, digit + 1):
            fact *= j

        print(f"Factorial of {digit} = {fact}")
        Sum += fact

print("Sum of odd digit factorials:", Sum)""")
Q15_Solution()
