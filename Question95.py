def Q95_Solution():
    print("Q_95.Print all the perfect number between m an d n")
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) numbe:"))
    Per_num=[]
    for i in range(num1,num2+1):
        proprer_divisior=[]
        for j in range (1,i):
            if i%j==0:
                proprer_divisior.append(j)
        A=sum(proprer_divisior)
        if A==i:
            Per_num.append(i)
    print('✅ ✅ ✅Perfect Numbers:',Per_num)

    print('''\n\nQ_95 Solution\n
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) numbe:"))
    Per_num=[]
    for i in range(num1,num2+1):
        proprer_divisior=[]
        for j in range (1,i):
            if i%j==0:
                proprer_divisior.append(j)
        A=sum(proprer_divisior)
        if A==i:
            Per_num.append(i)
    print('✅ ✅ ✅Perfect Numbers:',Per_num)''')
Q95_Solution()