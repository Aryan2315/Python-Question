def Q10_Solution():
    print("10.Multiply prime digit of any number")
    Number=list(str(input("Enter your Number:")))
    Product=1
    for i in Number:
        if int(i) ==1 or int(i) ==2 or int(i) ==3 or int(i) ==5 or int(i) ==7 :
            Product*=int(i)
    print("😎Sum of Even Digits from your Number:",Product)

    print("""\n\nSolution of Q7\n
    
    Number=list(str(input("Enter your Number:")))
    Product=1
    for i in Number:
        if int(i) ==1 or int(i) ==2 or int(i) ==3 or int(i) ==5 or int(i) ==7 :
            Product*=int(i)
    print("Sum of Even Digits from your Number:",Product)\n""")

Q10_Solution()

