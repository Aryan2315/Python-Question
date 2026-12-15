def Q126_Solution():
    print("126.Find the missing element in a series from 1 to n")
    l_ip=[]
    n = int(input("Enter the value of n: "))
    print("Enter the elements of the array:")
    for _ in range(n):
        l_ip.append(int(input(f"Element {_ + 1}: ")))
    print(l_ip)
    l_ip.sort()
    print(l_ip)
    for i in range(1, n + 1):
        if i not in l_ip:
            print(i)

Q126_Solution()