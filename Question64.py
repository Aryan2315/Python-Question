def Q64_Solution():
    print("Q_64.Reverse the character of a string but keep spaces in their original position")
    string=input("Enter Your string:")
    
    space_index=[]
    New_String=[]
    for i in string:
        if i==" ":
            print('Index of space:',string.index(i))
            space_index.append(string.index(i))
            
    for j in range(len(string)):
        New_String.append(string[-1-j])
    New_String=list(New_String)
    for j in space_index:
        New_String[j]= " "
    print("".join(New_String))
    print('❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌')
Q64_Solution()