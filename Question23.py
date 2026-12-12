def Q23_Solution():
    print('23.FInd the largest digit in a number')
    Num=input("Enter a number to find the greatest digit acorss the number:")
    L_num=Num[0]
    for digit in Num:
        if digit>L_num:
            L_num=digit
    print("Largest digit in your number:",L_num)

    print('''\n\nQ23 Solution\n
           Num=input("Enter a number to find the greatest digit acorss the number:")
    L_num=Num[0]
    for digit in Num:
        if digit>L_num:
            L_num=digit
    print("Largest digit in your number:",L_num)\n''')
Q23_Solution()