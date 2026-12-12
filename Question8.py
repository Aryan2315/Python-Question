def Q8_Solution():
    print("8.Multiply of all the digit of any number")
    Number=list(str(input("Enter Your Number to identify the product of digit in number:")))
    Product=1
    for i in Number:
        Product*=int(i)
    print("Product of digit in number:",Product)

    print("""\n\nSolution\n
          Number=list(str("Enter Your Number to identify the product of digit in number:"))
    Product=1
    for i in Number:
        Product*=int(i)
    print("Product of digit in number:",Product)\n""")

Q8_Solution()