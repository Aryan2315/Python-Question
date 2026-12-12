def Q27_Solution():
    print('27.Add smallest and lasrgest digit')
    Num=input('👆👆 ENter your number:')
    L_digit=Num[0]
    S_digit=Num[0]
    for digit in Num:
        if L_digit>digit:
            L_digit=digit
        elif S_digit<digit:
            S_digit=digit
    print('✅✅ Sum of largest and smallest digit:',int(S_digit)+int(L_digit))

    print('''\n\nQ27 Solution\n" \
    Num=input('👆👆 ENter your number:')
    L_digit=Num[0]
    S_digit=Num[0]
    for digit in Num:
        if L_digit>digit:
            L_digit=digit
        elif S_digit<digit:
            S_digit=digit
    print('✅✅ Sum of largest and smallest digit:',int(S_digit)+int(L_digit))"''')
Q27_Solution()