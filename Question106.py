def Q106_Solution():
    print("Q 106.Find and print nth Mega prime number")
    num=input("Enter your number to check that is your number is mega prime or not:")
    var =lambda x : 'Given number is Mega prime number' if '2357' in num else 'Given number is Mega prime number'
    print(var(num))

    print("""\nQ106 Solution\n\n
    num=input("Enter your number to check that is your number is mega prime or not:")
    var =lambda x : 'Given number is Mega prime number' if '2357' in num else 'Given number is Mega prime number'
    print(var(num))""")
Q106_Solution()