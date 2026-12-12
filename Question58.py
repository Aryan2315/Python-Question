def Q58_Solution():
    print("Q_58.Remove any element from specific index")
    Array=[]
    for i in range(int(input('Enter number of element in array:'))):
        Array.append(input(f"Enter {i+1} of element:"))
    index=int(input('Enter index to remove value from Array:'))
    if index<=len(Array)-1:
        
        A=Array[index]
        Array.remove(Array[index])    
        if A not in Array:    
            print("\nElement deleted succesfully........ ")
            print(Array)
    else:
        print("Invalid index.......")
        
    print("""\n\nQ_58 Solution\n
          Array=[]
    for i in range(int(input('Enter number of element in array:'))):
        Array.append(input(f"Enter {i+1} of element:"))
    index=int(input('Enter index to remove value from Array:'))
    if index<=len(Array)-1:
        
        A=Array[index]
        Array.remove(Array[index])    
        if A not in Array:    
            print("\nElement deleted succesfully........ ")
            print(Array)
    else:
        print("Invalid index.......")""")
Q58_Solution()