def Q125_Solution():
    print("\nQ125.Rearrange the array to alternate between high and low values\n")
    A=[]
    for i in range(int(input("How many element will be in list"))):
        A.append(int(input(f"Enter a {i} element of array:")))
    print("List before rearrangement:",A)
    mid=int(len(A)/2)
    for i in range(len(A)):
        for j in range(i):
            if(A[i]<A[j]):
                A[j],A[i]=A[i],A[j]
    print("List after sorting:",A)
    for j,k in zip(range(0,mid,2),range(-mid-1,0,2)):
        A[j],A[k]=A[k],A[j]

    print("List after rearrangement:",A)
    for j in range(0,len(A),2):
        for i in range(0,j,2):
            if(A[i]<A[j]):
                A[j],A[i]=A[i],A[j]
        
    
    print("List after rearrangement:",A)

Q125_Solution()