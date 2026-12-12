def Q93_Solution():
    print("93.Find all the mega prime number between m and n")
    num=int(input("⤴️ ⤴️ ⤴️ Enter number:"))
    for i in range(2,num):
        if num%i==0:
            print("❌❌❌ Given number is not prime number")
            break
    else:
        print("✅✅✅ Given number is prime number")
        num=str(num)
        if num not in '2357':
            print("Given number is not Mega prime number")
        else:
            print('✅✅✅ Given number is Mega prime number')

        print('''\n\nQ93_Solution\n
                  num=int(input("⤴️ ⤴️ ⤴️ Enter number:"))
    for i in range(2,num):
        if num%i==0:
            print("❌❌❌ Given number is not prime number")
            break
    else:
        print("✅✅✅ Given number is prime number")
        num=str(num)
        if num not in '2357':
            print("Given number is not Mega prime number")
        else:
            print('✅✅✅ Given number is Mega prime number')''')
Q93_Solution()