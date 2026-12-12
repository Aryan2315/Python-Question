def Q70_Solution():
    print("Q_70.Remove all the occurence of a given character from the string")
    string='iuhui erliufhe ieufhofih'
    string=list(string)
    new_string=[]
    print(string)
    for i in string:
        if i not in new_string or i==" " in new_string:
            new_string.append(i)
    print("➡️➡️ Final string after removing all the duplicates: ➡️➡️",''.join(new_string))
    
    print('''\n\nQ70 Solution\n
          string='iuhui erliufhe ieufhofih'
    string=list(string)
    new_string=[]
    print(string)
    for i in string:
        if i not in new_string or i==" " in new_string:
            new_string.append(i)
    print("➡️➡️ Final string after removing all the duplicates: ➡️➡️",''.join(new_string))''')
Q70_Solution()
