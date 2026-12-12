def Q88_Solution():
    print("Q88.A number is Automorphic if its square ends with the same digits as the number")
    num = input("\n⤴️⤴️⤴️ Enter number to check is your number is Automorphic or not:")
    sqr_num = str(int(num) ** 2)
    print(sqr_num)

    A = str(num)
    Len_A = len(A)

    for i in range(-Len_A, 0, 1):
        if sqr_num[i] != A[i]:
            print("❌❌❌Given number is not Automorphic number")
            
            break
    else:
        print("✅✅✅Given number is Automorphic number")
    
    print('''\n\nQ88 Solution \n
          num = input("\n⤴️⤴️⤴️ Enter number to check is your number is Automorphic or not:")
    sqr_num = str(int(num) ** 2)
    print(sqr_num)

    A = str(num)
    Len_A = len(A)

    for i in range(-Len_A, 0, 1):
        if sqr_num[i] != A[i]:
            print("❌❌❌Given number is not Automorphic number")
            
            break
    else:
        print("✅✅✅Given number is Automorphic number")''')

    
Q88_Solution()
