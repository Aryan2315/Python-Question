def Q29_Solution():
    print('29.Convert decimal number into binary')
    num=int(input("👆👆 Enter your number:"))
    binary=''
    if num==0:
        binary=0
    else :
        while num>0:
            if num%2==0:
                binary='0'+binary
            else:
                binary='1'+binary
            num=num//2
    print('Decimal to Binary:0b',binary)
Q29_Solution()