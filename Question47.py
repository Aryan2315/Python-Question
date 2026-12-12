def Q47_Solution():
    print("Q47.Find largest prime number from array")
    Array=[]
    res_prime=[]
    num=int(input("Enter number of element in array:"))
    for i in range(num):
        Array.append(int(input(f"Enter {i+1} element in array:")))
    
    res_prime = []

    for i in Array:
        if i < 2:
            continue  # 0 and 1 are not prime numbers
            
        # Check numbers from 2 up to (i - 1)
        for j in range(2, i):
            if i % j == 0:
                break  
        else:
            if i not in res_prime:
                res_prime.append(i)

    print(res_prime)
    print('''\n\nQ47_Solution\n
          Array=[]
    res_prime=[]
    num=int(input("Enter number of element in array:"))
    for i in range(num):
        Array.append(int(input(f"Enter {i+1} element in array:")))
    
    res_prime = []

    for i in Array:
        if i < 2:
            continue  # 0 and 1 are not prime numbers
            
        # Check numbers from 2 up to (i - 1)
        for j in range(2, i):
            if i % j == 0:
                break  
        else:
            if i not in res_prime:
                res_prime.append(i)

    print(res_prime)''')
    
    
Q47_Solution()

