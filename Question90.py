def Q90_Solution():
    print("Q_90.A number is Tech if it has an even number of digit,\n split into two halves.and square of their sum equals the number")
    num=input ("⤴️ ⤴️ ⤴️ Enter number :")
    A=len(num)
    First_half=[]
    second_half=[]
    if A%2==0:
        F_sum=str(0)
        S_sum=str(0)
        for i in range(int(A/2)):
            First_half.append(num[i])
            second_half.append(num[i+int(A/2)])
        for i,j in zip(First_half,second_half):
            F_sum+=i
            S_sum+=j
        if int(num) == (int(F_sum)+int(S_sum))**2:
            print("✅✅✅Given number is Tech Number",(int(F_sum)+int(S_sum))**2)
        else:
            print("❌❌❌ Given number is not a Magic Number")
    else:
        print("❌❌❌ Given number is not a Magic Number because of odd number of digit in number")

    print('''\n\nQ90_Solution\n
    num=input ("⤴️ ⤴️ ⤴️ Enter number :")
    A=len(num)
    First_half=[]
    second_half=[]
    if A%2==0:
        F_sum=str(0)
        S_sum=str(0)
        for i in range(int(A/2)):
            First_half.append(num[i])
            second_half.append(num[i+int(A/2)])
        for i,j in zip(First_half,second_half):
            F_sum+=i
            S_sum+=j
        if int(num) == (int(F_sum)+int(S_sum))**2:
            print("✅✅✅Given number is Tech Number",(int(F_sum)+int(S_sum))**2)
        else:
            print("❌❌❌ Given number is not a Magic Number")
    else:
        print("❌❌❌ Given number is not a Magic Number because of odd number of digit in number")''')
Q90_Solution()