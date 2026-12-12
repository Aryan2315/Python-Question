def Q97_Solution():
    print('Q_97.Print all the Neon number between m an d n')
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) numbe:"))
    Neon_Number=[0]
    for i in range(num1,num2):
        sqr=str(i**2)
        Sum=0
        for j in sqr:
            Sum+=int(j)
        if Sum==i:
            Neon_Number.append(i)
    print("✅✅✅ Neon number is given range:",Neon_Number)

    print('''\n\nQ97 Solution\n \
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) numbe:"))
    Neon_Number=[0]
    for i in range(num1,num2):
        sqr=str(i**2)
        Sum=0
        for j in sqr:
            Sum+=int(j)
        if Sum==i:
            Neon_Number.append(i)
    print("Neon number is given range:",Neon_Number)''')
Q97_Solution()