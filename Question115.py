def Q115_Solution():
    print('Q_115.Find the greatest common divisor(GCD) of three numbers.')
    num1,num2,num3=int(input("Enter first number for GCD:")),int(input("Enter second number for GCD:")),int(input("Enter third number for GCD:"))
    N=[num1,num2,num3]
    print(N)
    N.sort()
    factor1,factor2,factor3=[],[],[]
    k,j,i=2,2,2
    while N[0]>1:
            if N[0]%i==0:
                N[0]//=i
                factor1.append(i)
            else :
                i+=1

    while N[1]>1:
            if N[1]%j==0:
                N[1]//=j
                factor2.append(j)
            else :
                j+=1
    while N[2]>1:
                if N[2]%k==0:
                    N[2]//=k
                    factor3.append(k)
                else :
                    k+=1
    print(factor1,factor2,factor3)
    A=[]
  
    for i in factor1:
            if i in factor2 and factor3:
                A.append(i)
            
    if len(A)!=0:  
        print("Greatest Common digit in given numbers:",max(A))
    else:
        print("No any Greatest Common digit in given numbers ")
    print('''\nQ115 Solution\n\n
    num1,num2,num3=int(input("Enter first number for GCD:")),int(input("Enter second number for GCD:")),int(input("Enter third number for GCD:"))
    N=[num1,num2,num3]
    print(N)
    N.sort()
    factor1,factor2,factor3=[],[],[]
    k,j,i=2,2,2
    while N[0]>1:
            if N[0]%i==0:
                N[0]//=i
                factor1.append(i)
            else :
                i+=1

    while N[1]>1:
            if N[1]%j==0:
                N[1]//=j
                factor2.append(j)
            else :
                j+=1
    while N[2]>1:
                if N[2]%k==0:
                    N[2]//=k
                    factor3.append(k)
                else :
                    k+=1
    print(factor1,factor2,factor3)
    A=[]
  
    for i in factor1:
            if i in factor2 and factor3:
                A.append(i)
            
    if len(A)!=0:  
        print("Greatest Common digit in given numbers:",max(A))
    else:
        print("No any Greatest Common digit in given numbers ")''')
Q115_Solution()