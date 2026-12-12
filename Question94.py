def Q94_Solution():
    print("Q_94.Find all the SPY prime number between m and n")
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) numbe:"))
    Spy_number=[]
    for i in range(num1,num2):
        A=list(str(i))
        Sum=0
        product=1
        for i in A:
            Sum+=int(i)
            product*=int(i)
        if Sum==product:
            Spy_number.append(''.join(A))
    print("✅✅✅ Spy numbers in given range:",Spy_number)
    
    print('''\n\nQ94_Solution\n
              num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) numbe:"))
    Spy_number=[]
    for i in range(num1,num2):
        A=list(str(i))
        Sum=0
        product=1
        for i in A:
            Sum+=int(i)
            product*=int(i)
        if Sum==product:
            Spy_number.append(''.join(A))
    print("✅✅✅ Spy numbers in given range:",Spy_number)''')
Q94_Solution()