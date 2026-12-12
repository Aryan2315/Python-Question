def Q56_Solution():
    print("Q56.Find that number which is repeated less than two time and award it as a unique number")
    Array=[]
    for i in range(int(input("\nEnter number of element in array:"))):
        Array.append(int(input(f"Enter the {1+i} element of array:")))
    print()
    for j in Array:
        if Array.count(j)<2:
            print(f'\n{j} is an unique number')
            
    print('''\n\nQ56 Solution\n
          Array=[]
    for i in range(int(input("\nEnter number of element in array:"))):
        Array.append(int(input(f"Enter the {1+i} element of array:")))
    print()
    for j in Array:
        if Array.count(j)<2:
            print(f'\n{j} is an unique number')''')
Q56_Solution()