def Q24_Solution():
    print("24.Find the smallest digit in  number")
    Num=input("👆👆 Enter your number:")
    N_list=Num[0]
    for i in Num:
        if N_list<i:
            i=N_list
    print("✅✅ Smallest digit in youn number:",i)
    print('''\n\nQ 24 Sulution\n
          Num=input("enter your number:")
    N_list=Num[0]
    for i in Num:
        if N_list<i:
            i=N_list
    print(i)\n''')
Q24_Solution()