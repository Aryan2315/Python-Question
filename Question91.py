def Q91_Solution():
    print('91.A number is Evil if the number of 1 is in its binary representation is even')
    num=int(input("⤴️ ⤴️ ⤴️ Enter Your Number:"))
    A=str(bin(num))
    B=A.count(str(1))
    if B%2==0:
        print("✅✅✅ Evil Number")
    else:
        print("❌❌❌ Not an evil  number")

    print('''\n\nQ91_Solution\n
             num=int(input("⤴️ ⤴️ ⤴️ Enter Your Number:"))
    A=str(bin(num))
    B=A.count(str(1))
    if B%2==0:
        print("✅✅✅ Evil Number")
    else:
        print("❌❌❌ Not an evil  number")''')
Q91_Solution()