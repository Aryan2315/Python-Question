def Q69_Solution():
    print('Q_69.Replace duplicate character in a sring with *, keeping the first occurence')
    string=input("Enter your string:")
    string=list(string)
    print(string)
    for i in range(len(string)):
       for j in range(i+1,len(string)):
           if string[i]==string[j] and string[i]!=' ':
               string[j]='*'
    print(''.join(string))
    
    print('''\n\nQ69 Solution\n
          string=input("Enter your string:")
    string=list(string)
    print(string)
    for i in range(len(string)):
       for j in range(i+1,len(string)):
           if string[i]==string[j] and string[i]!=' ':
               string[j]='*'
    print(''.join(string))''')
Q69_Solution()