def Q31_Solution():
    print('31.Find the least Common Divisior of two number')
    num1=abs(int(input("Enter your first number:")))
    num2=abs(int(input("Enter your second number:")))
    N1_list=[]
    N2_list=[]
    for i in range (1,num1+1):
        if num1%i==0:
            N1_list.append(i)
    for j in range(1,num2+1):
        if num2%j==0:
            N2_list.append(j)
    print(N2_list,N1_list)
    if len(N1_list)>len(N2_list):
        for k in N1_list:
            #for l in N2_list:
            if k in N2_list:
                print(k,end=",")
        print(",✅✅ These are the least common multiple in your given numbers")
    else:
        for k in N2_list:
            #for l in N2_list:
            if k in N1_list:
                print(k,end=",")
        print(",✅✅ These are the least common multiple in your given numbers")
    print('''\n\nQ30 solution\n
          
    num1=int(input("Enter your first number:"))
    num2=int(input("Enter your second number:"))
    N1_list=[]
    N2_list=[]
    for i in range (1,num1):
        if num1%i==0:
            N1_list.append(i)
    for j in range(1,num2):
        if num2%j==0:
            N2_list.append(j)
    print(N2_list,N1_list)
    for k in N1_list:
        #for l in N2_list:
        if k in N2_list:
            print(k,end=" ")
    print("✅✅ These are the common multiple in your given numbers")\n ''')
Q31_Solution()