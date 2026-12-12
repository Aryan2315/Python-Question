def Q54_Solution():
    print("Q54.Print all prime number from array")
    Array=[]
    for j in Array:
        for i in range(2,j):
            if j%i==0:
                break
        else:
            print("Prime number in array:",j)
    
    print("""\n\nQ_54 Solution\n
              Array=[]
    for j in Array:
        for i in range(2,j):
            if j%i==0:
                break
        else:
            print("Prime number in array:",j)
    """)
Q54_Solution()