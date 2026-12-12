def Q3_Solution ():
    print("3. Multiply all the factor")
    factors=[]
    Product=[]
    Mult=1
    Number=int(input("Enter the Number to identiify the factor of the number:"))
    for i in range(1,Number+1):
        if Number%i==0:
            factors.append(i)
            A=Mult*i
            Product.append(A)
        else:
            continue
    print("Factors of your number:",factors)
    print("Multiply of your factor:",Product)

def Q3_Output():
    print('''print("3.Multiply all the factor")
    factors=[]
    Product=[]
    Mult=1
    Number=int(input("Enter the Number to identiify the factor of the number:"))
    for i in range(1,Number+1):
        if Number%i==0:
            factors.append(i)
            Product.append(Mult*i)
        else:
            continue
    print("Factors of your number:",factors)
    print("Multiply of your factor:",Product)\n\n''')

Q3_Output()
Q3_Solution()