def Q75_Solution():
    print('Q75.Check if one string is a rotation of another')
    string1=list(input("Enter first string:"))
    string2=list(input("Enter second string:"))
    string2.reverse()
    for i,j in zip(string1,string2):
        if i!=j:
            print('String 1 is not the reverse of second string')
            break
    else:
        print("String 1 is the reverse of second string")
        
    print('''\n\nQ75 Solution\n
                print('Q75.Check if one string is a rotation of another')
string1=list(input("Enter first string:"))
string2=list(input("Enter second string:"))
string2.reverse()
for i,j in zip(string1,string2):
    if i!=j:
        print('String 1 is not the reverse of second string')
        break
else:
    print("String 1 is the reverse of second string")''')
    
Q75_Solution()