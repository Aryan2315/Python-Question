def Q78_Solution():
    print("Q 78.Convert all character of a into lower case with using lower()")
    string=input("\nEnter your string:")
    string=list(string)
    print(ord('a'))#97
    print(ord("z"))#122
    print(ord('A'))#65
    print(ord('Z'))#90
    for i in range(len(string)):
        if 97<=ord(string[i])<=122:
            pass
        elif 65<=ord(string[i])<=90:
            New=ord(string[i])+32
            string[i]=chr(New)
    print('\nAll letter of your string converted into small case:','' .join(string))
    
    print("""\n\nQ77 Solution\n
              string=input("Enter your string:")
    string=list(string)
    print(ord('a'))#97
    print(ord("z"))#122
    print(ord('A'))#65
    print(ord('Z'))#90
    for i in range(len(string)):
        if 97<=ord(string[i])<=122:
            pass
        elif 65<=ord(string[i])<=90:
            New=ord(string[i])+32
            string[i]=chr(New)
    print('\nAll letter of your string converted into small case:','' .join(string))""")
Q78_Solution()