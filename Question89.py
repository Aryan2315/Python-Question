def Q89_Solution():
    print("Q_89.A number is magic number if the recursive sum of its digits eventually becomes 1")
    num=int(input("⤴️ ⤴️ ⤴️ Enter Number:"))
    def Digit_sum(num):
        if num==0:
            return 0
        return num%10+ Digit_sum(num//10)
    def is_magic(num):
        if num<10:
            return num==1
        return is_magic(Digit_sum(num))
    if is_magic(num):
        print("✅✅✅Given number is a Magic Number ")
    else:
        print("❌❌❌ Given number is not Magic Number")

    print('''\n\nQ89_Solution\n
          num=int(input("⤴️ ⤴️ ⤴️ Enter Number:"))
    def Digit_sum(num):
        if num==0:
            return 0
        return num%10+ Digit_sum(num//10)
    def is_magic(num):
        if num<10:
            return num==1
        return is_magic(Digit_sum(num))
    if is_magic(num):
        print("✅✅✅Given number is a Magic Number ")
    else:
        print("❌❌❌ Given number is not Magic Number")''')
Q89_Solution()