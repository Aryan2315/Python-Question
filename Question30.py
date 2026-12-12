def Q30_Solution():
    print('30.Find the greatest Common Divisior of two number')
    num1=int(input("👆👆 Enter your first number:"))
    num2=int(input("👆👆 Enter your second number:"))
    N1_list=[]
    N2_list=[]
    K=[]
    for i in range (1,num1):
        if num1%i==0:
            N1_list.append(i)
    for j in range(1,num2):
        if num2%j==0:
            N2_list.append(j)
    print(N2_list,N1_list)
    for k in N1_list:
        if k in N2_list:
            K.append(k)
    
    H_num=K[0]
    for digit in K:
        if H_num<digit:
            H_num=digit
    print('✅✅ Greatest commom divisior betweeen your given number:',H_num)

    print("""\n\nQ30 Solution\n
          num1=int(input("👆👆 Enter your first number:"))
    num2=int(input("👆👆 Enter your second number:"))
    N1_list=[]
    N2_list=[]
    K=[]
    for i in range (1,num1):
        if num1%i==0:
            N1_list.append(i)
    for j in range(1,num2):
        if num2%j==0:
            N2_list.append(j)
    print(N2_list,N1_list)
    for k in N1_list:
        if k in N2_list:
            K.append(k)
    
    H_num=K[0]
    for digit in K:
        if H_num<digit:
            H_num=digit
    print('✅✅ Greatest commom divisior betweeen your given number:',H_num)\n """)
Q30_Solution()