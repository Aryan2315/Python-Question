def Q52_Solution():
    print("Q_52.Merge prime number from both of array and sort it")
    Array1, Array2 = [], []
    for i in range(int(input("enter number element in first array:"))):
        Array1.append(int(input(f"Enter {i+1} of element in array1:")))
    for i in range(int(input("enter number element in second array:"))):
        Array1.append(int(input(f"Enter {1+i} of element in array2:")))
    
    prime_res = []
    Array = Array2 + Array1
    
    \
    for i in Array:
        if i < 2:
            continue
        for j in range(2, i):
            if i % j == 0:
                break
        else:
            if i not in prime_res:
                prime_res.append(i)
                
    print("Extracted Primes (Unsorted):", prime_res)
    
    
    n = len(prime_res)
    for i in range(n):
        for j in range(0, n - i - 1):
            
            if prime_res[j] > prime_res[j+1]:
                
                prime_res[j+1], prime_res[j] = prime_res[j], prime_res[j+1]
                
    print("Final Sorted Primes:", prime_res)
    
    print('''\n\nQ52 Solution\n
          Array1, Array2 = [], []
    for i in range(int(input("enter number element in first array:"))):
        Array1.append(int(input(f"Enter {i+1} of element in array1:")))
    for i in range(int(input("enter number element in second array:"))):
        Array1.append(int(input(f"Enter {1+i} of element in array2:")))
    
    prime_res = []
    Array = Array2 + Array1
    
    \
    for i in Array:
        if i < 2:
            continue
        for j in range(2, i):
            if i % j == 0:
                break
        else:
            if i not in prime_res:
                prime_res.append(i)
                
    print("Extracted Primes (Unsorted):", prime_res)
    
    
    n = len(prime_res)
    for i in range(n):
        for j in range(0, n - i - 1):
            
            if prime_res[j] > prime_res[j+1]:
                
                prime_res[j+1], prime_res[j] = prime_res[j], prime_res[j+1]
                
    print("Final Sorted Primes:", prime_res)''')
            
Q52_Solution()