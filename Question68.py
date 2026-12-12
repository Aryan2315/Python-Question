def Q68_Solution():
    print('Q_68.Reverse only the digit in a string while keeping the other character in place')
    string=input('Enter your string which have numerical value:')
    string=list(string)
    idx_num=[]
    val_string=[]
   
    for i,value in enumerate(string):
        if value in ['1','2','3','4','5','6','7','8','9','0']:
            idx_num.append(i)
            val_string.append(value)
    
    for i in range(int(len(val_string)/2)):
        val_string[i],val_string[-i-1]=val_string[-i-1],val_string[i]
    
        for i,j in zip(idx_num,val_string) :
        
            string[i]=j
    print("".join(string))
    print('''\n\nQ68 Solution\n
          string=input('Enter your string which have numerical value:')
    string=list(string)
    idx_num=[]
    val_string=[]
   
    for i,value in enumerate(string):
        if value in ['1','2','3','4','5','6','7','8','9','0']:
            idx_num.append(i)
            val_string.append(value)
    
    for i in range(int(len(val_string)/2)):
        val_string[i],val_string[-i-1]=val_string[-i-1],val_string[i]
    
        for i,j in zip(idx_num,val_string) :
        
            string[i]=j
    print("".join(string))''')
Q68_Solution()