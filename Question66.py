def Q66_Solution():
    print('Q_66.Count how many times any character is repeated')
    string=input('Enter your string:')
    Repeated=[]
    for i in string:
        count=0
        for j in string:
            if i==j:
                
                    count+=1
        if [i,count] not in Repeated:
            Repeated.append([i,count])
    print('🥴🥴 Which element is repeated how many times:',Repeated)
        
    print('''\n\nQ_66 Solution\n
          string=input('Enter your string:')
    Repeated=[]
    for i in string:
        count=0
        for j in string:
            if i==j:
                
                    count+=1
        if [i,count] not in Repeated:
            Repeated.append([i,count])
    print('🥴🥴 Which element is repeated how many times:',Repeated)''')
        
Q66_Solution()