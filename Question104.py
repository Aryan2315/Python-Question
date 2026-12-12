def Q104_Solution():
    print("104.Find and Print the nth prime number")
    num1=int(input("Enter your number to get nth prime number:"))
    count=0
    num=2
    while True:
        prime=True

        for i in range(2,num):
            if num%i==0:
                prime=False
                break
        if prime:
            count+=1
            if count==num1:
                print(num)
                break
        num += 1
    print('''\nQ_104 Solution\n\n
              num1=int(input("Enter your number to get nth prime number:"))
    count=0
    num=2
    while True:
        prime=True

        for i in range(2,num):
            if num%i==0:
                prime=False
                break
        if prime:
            count+=1
            if count==num1:
                print(num)
                break
        num += 1''')
Q104_Solution()