def Q65_Solution():
    print('65.Check is the stirng is pallindrom or not')
    string=input("Enter your string:")
    for i in range(len(string)):
        if string[i]==string[-1-i]:
            a= 'Pallindrome string.......'
        
        else:
            a='Not a Pallindrome string......'
            print(a)
            break
    if a=='Pallindrome string.......':
        print(a)
    elif a=='Not a Pallindrome string.......':
        print(a)
    print('''\n\nQ_65 Solution\n
          print('65.Check is the stirng is pallindrom or not')
    string=input("Enter your string:")
    for i in range(len(string)):
        if string[i]==string[-1-i]:
            a= 'Pallindrome string.......'
        
        else:
            a='Not a Pallindrome string......'
            print(a)
            break
    if a=='Pallindrome string.......':
        print(a)
    elif a=='Not a Pallindrome string.......':
        print(a)''')    
    
Q65_Solution()
        