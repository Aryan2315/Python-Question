def Q101_Solution():
    print("Q 101.Print all the Tech number between m an d n")
    num=input("Enter your number to check is your number Tech or not:")
    F_A=int(len(num)/2)
    A=num[0:F_A]
    B=num[F_A:len(num)]
    Sqr=(int(A)+int(B))**2
    if Sqr==int(num):
        print("Given Number is tech number")
    else:
        print("Given number is not tech number")

    print("""\nQ101 Solution\n\n
              print("Q 101.Print all the Tech number between m an d n")
    num=input("Enter your number to check is your number Tech or not:")
    F_A=int(len(num)/2)
    A=num[0:F_A]
    B=num[F_A:len(num)]
    Sqr=(int(A)+int(B))**2
    if Sqr==int(num):
        print("Given Number is tech number")
    else:
        print("Given number is not tech number")""")

Q101_Solution()