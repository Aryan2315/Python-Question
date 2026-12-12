def Q103_Solution():
    print('Q_103.Print all the Evil number between m an d n')
    num=int(input("Enter your number to check, Is the number Evil or not:"))
    binary=''
    while num>0:
        binary=str(num%2)+binary
        num//=2
    print(binary)
    var= lambda binary: 'Evil number' if binary.count('1')%2==0 else 'Non Evil Number'
    print(var(binary))

    print('''\nQ103_Solution\n\n
    num=int(input("Enter your number to check, Is the number Evil or not:"))
    binary=''
    while num>0:
        binary=str(num%2)+binary
        num//=2
    print(binary)
    var= lambda binary: 'Evil number' if binary.count('1')%2==0 else 'Non Evil Number'
    print(var(binary))''')
Q103_Solution()