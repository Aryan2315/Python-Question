def Q109_Solution():
    print("109.Find and print the nth Automorphic number")
    num=int(input("Enter numbeer to check- Is the number is Automprphic or not:"))
    var = lambda n: str(n**2).endswith (str(n))
    if var(num):
        print("Given number is  Automorphic number:",num)
    else:
        print("Given number is not Automorphic number:",num)
    

Q109_Solution()