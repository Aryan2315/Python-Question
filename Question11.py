def Q11_Solution():
    print("11.Add prime digit of any number")
    Number=list(str(input("Enter your Number:")))
    Sum=0
    for i in Number:
        if int(i) ==1 or int(i) ==2 or int(i) ==3 or int(i) ==5 or int(i) ==7 :
            Sum+=int(i)
    print("😎Sum of Even Digits from your Number:",Sum)

    print("""\n\nSolution of Q7\n
    
    Number=list(str(input("Enter your Number:")))
    Sum=0
    for i in Number:
        if int(i) ==1 or int(i) ==2 or int(i) ==3 or int(i) ==5 or int(i) ==7 :
            Sum+=int(i)
    print("Sum of Even Digits from your Number:",Sum)\n""")
Q11_Solution()