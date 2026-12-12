def Q92_Solution():
    print("92.Find all numbers between m and n that are twisted prime")
    num1=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) Number:"))
    num2=int(input("⤴️ ⤴️ ⤴️ Enter end(n) Number:"))
    Prime_Numbers=[]
    r_prime_number=[]
    t_prime=[]
    for i in range(num1,num2):
        for j in range(2,i):
            if i%j==0:
                break
        else:
            A=str(i)
            Prime_Numbers.append(A)
            r_prime_number.append(int("".join(reversed(A))))
    
    for j in r_prime_number:
        for k in range(2,int(j)):
            if int(j)%k==0:
                break
        else:
            t_prime.append(int(j))
    print("➡️ ➡️ ➡️ These number are the twisted prime number in your given range:\n",t_prime)
    
    print('''\n\nQ92_Solution\n
              num1=int(input("⤴️ ⤴️ ⤴️ Enter starting(m) Number:"))
    num2=int(input("⤴️ ⤴️ ⤴️ Enter end(n) Number:"))
    Prime_Numbers=[]
    r_prime_number=[]
    t_prime=[]
    for i in range(num1,num2):
        for j in range(2,i):
            if i%j==0:
                break
        else:
            A=str(i)
            Prime_Numbers.append(A)
            r_prime_number.append(int("".join(reversed(A))))
    
    for j in r_prime_number:
        for k in range(2,int(j)):
            if int(j)%k==0:
                break
        else:
            t_prime.append(int(j))
    print("➡️ ➡️ ➡️ These number are the twisted prime number in your given range:\n",t_prime)''')
Q92_Solution()