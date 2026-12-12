def Q96_Solution():
    print("Q_96.Print all the Strong number between m an d n")
    def factorial(n):
        if n==1 or n==0 :
            return 1
        return n*factorial(n-1)
    strong_number=[]
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) numbe:"))
    for i in range(num1,num2+1):
        Sum=0
        i=str(i)
        for j in i:
            A=factorial(int(j))
            Sum+=A
        if Sum==int(i):
            strong_number.append(int(i))
    print("✅ ✅ ✅ Strong numbers in given range:",strong_number)

    print('''\n\nQ96 Solution\n
        def factorial(n):
            if n==1 or n==0 :
                return 1
            return n*factorial(n-1)
    strong_number=[]
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) numbe:"))
    for i in range(num1,num2+1):
        Sum=0
        i=str(i)
        for j in i:
            A=factorial(int(j))
            Sum+=A
        if Sum==int(i):
            strong_number.append(int(i))
    print("✅ ✅ ✅ Strong numbers in given range:",strong_number)''')
Q96_Solution()
