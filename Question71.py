def Q71_Solution():
    print('71.Check is string contains only unique number(non repeating element)')
    string = input('Enter your string to check its uniqueness ignore spaces as repeated character: ')

    for i in range(len(string)):
        for j in range(i+1, len(string)):
            if string[i] == string[j] and string[i] != ' ':
                print("This is not a unique string:")
                break
        else:
            continue   

        break         
    else:
        print("This is unique string")
    print('''\n\nQ71 Solution\n
          string = input('Enter your string to check its uniqueness ignore spaces as repeated character: ')

    for i in range(len(string)):
        for j in range(i+1, len(string)):
            if string[i] == string[j] and string[i] != ' ':
                print("This is not a unique string:")
                break
        else:
            continue   

        break         
    else:
        print("This is unique string")''')
Q71_Solution()