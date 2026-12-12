def Q122_Solution():
    print("Q_122.Sort the array in ascending order using MergeSort")
    A=[]
    for i in range(int(input("Enter number of element will be in array:"))):
        A.append(int(input(f"Enter {i} of element:")))
    print(A)
    for i in range(len(A)-1):
        for j in range(len(A)-1-i):
            if A[j]>A[1+j]:
                A[j],A[1+j]=A[j+1],A[j]
    print("Sorted Array:",A)

    print(""" A=[]
        for i in range(int(input("Enter number of element will be in array:"))):
            A.append(int(input(f"Enter {i} of element:")))
        print(A)
        for i in range(len(A)-1):
            for j in range(len(A)-1-i):
                if A[j]>A[1+j]:
                    A[j],A[1+j]=A[j+1],A[j]
        print("Sorted Array:",A)""")
Q122_Solution()