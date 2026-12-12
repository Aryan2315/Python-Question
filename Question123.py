# def Q123_Solution():
A=[1,2,14,6,8,9]
print(A)
A.sort()
for i in range(min(A),max(A)):
    if A[i]!=i:
        A.insert(i,i)
print(A)