def Q57_Solution():
    print('Q_57.Check to array is it pallindrom or not')
    Array=[]
    for i in range(int(input("\nEnter number of element in array:"))):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    a=int(len(Array)/2)
    for i in range(a):
        if Array[i]!=Array[-1-i]:
            print("\nNone Pallindromic array")
            break
    else:
        print("\nPallindromic Array")
    
    print("""\n\nQ_57 Solution\n
          Array=[]
    for i in range(int(input("Enter number of element in array:"))):
        Array.append(int(input(f"Enter {i+1} element of array:")))
    a=int(len(Array)/2)
    for i in range(a):
        if Array[i]!=Array[-1-i]:
            print("None Pallindromic array")
            break
    else:
        print("Pallindromic Array")""")
Q57_Solution()