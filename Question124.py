def Q124_Solution():
    print('124.Replace each element with the next greatest element on its right')
    A=[]
    for i in range(int(input("How many element will be in list:"))):
        A.append(int(input(f"Enter a {i} element in list:")))

    print("\nList Before Sorting:",A)
    for j in range(len(A)):
        for k in range(j):
            if(A[k]<A[j]):
                A[k],A[j]=A[j],A[k]

    print("\nList After Sorting:",A)

    print("""\n\nSolution of Q 124\n
        print('124.Replace each element with the next greatest element on its right')
    A=[]
    for i in range(int(input("How many element will be in list:"))):
        A.append(int(input(f"Enter a {i} element in list:")))

    print("\nList Before Sorting:",A)
    for j in range(len(A)):
        for k in range(j):
            if(A[k]<A[j]):
                A[k],A[j]=A[j],A[k]

    print("\nList After Sorting:",A)
    """)
Q124_Solution()