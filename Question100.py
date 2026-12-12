def Q100_Solution():
    print("Q_100.Print all the Automorphic number between m an d n")
    num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")), int(input("⤴️ ⤴️ ⤴️ Enter end(n) number:"))
    Automorphic_number=[]
    for i in range(num1,num2):
        sqr=str(i**2)
        sqr
        A=str(i)
        len_num=len(A)
        for j in range(-len_num,0):
            if sqr[j]!=A[j+len_num]:
                break
        else:
            Automorphic_number.append({A:sqr})
    print("\n✅✅✅ Automorphic numbers in the given range:",Automorphic_number)

    print("""\n\nQ_100 Solution\n
              num1,num2=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) number:")), int(input("⤴️ ⤴️ ⤴️ Enter end(n) number:"))
    Automorphic_number=[]
    for i in range(num1,num2):
        sqr=str(i**2)
        sqr
        A=str(i)
        len_num=len(A)
        for j in range(-len_num,0):
            if sqr[j]!=A[j+len_num]:
                break
        else:
            Automorphic_number.append({A:sqr})
    print("\n✅✅✅ Automorphic numbers in the given range:",Automorphic_number)""")
Q100_Solution()