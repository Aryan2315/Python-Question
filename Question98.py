def Q98_Solution():
    print("Q_98.Print all the Armstrong number between m an d n")
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) number:"))
    Armstrong_number=[0]
    for i in range(num1,num2+1):
        A=str(i)
        len_num=len(A)
        Sum=0
        for j in A:
            Sum+=int(j)**len_num
        if Sum== i:
            Armstrong_number.append(i)
    print('\n✅ ✅ ✅Armstrong numbers in given range:',Armstrong_number)

    print('''\n\nQ98 Solution\n
              num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")),int(input("⤴️ ⤴️ ⤴️ Enter last(n) number:"))
    Armstrong_number=[0]
    for i in range(num1,num2+1):
        A=str(i)
        len_num=len(A)
        Sum=0
        for j in A:
            Sum+=int(j)**len_num
        if Sum== i:
            Armstrong_number.append(i)
    print('\n✅ ✅ ✅Armstrong numbers in given range:',Armstrong_number)''')
Q98_Solution()
