def Q42_Solution():
    print("Q_42.Merge two array and sort it down")
    Num1=int(input("Enter number of elemnt in array1:"))
    Num2=int(input('Enter number of element in array2:'))
    Array1=[]
    Array2=[]
    for i in range(Num1):
        Array1.append(int(input(f"Enyer {i} elemnet of Array1:")))
    for i in range(Num2):
        Array2.append(int(input(f"Enyer {i} elemnet of Array2:")))
    Final_Array=Array2+Array1
    for i in range(len(Final_Array)):
        for j in range(0,len(Final_Array)-1-i):
            if Final_Array[j]>Final_Array[j+1]:
                Final_Array[j],Final_Array[j+1]=Final_Array[j+1],Final_Array[j]
    print("Final sorted array after concatination of two array:",Final_Array)
    
    print("""\n\nQ_42 Solution\n
          Num1=int(input("Enter number of elemnt in array1:"))
    Num2=int(input('Enter number of element in array2:'))
    Array1=[]
    Array2=[]
    for i in range(Num1):
        Array1.append(int(input(f"Enyer {i} elemnet of Array1:")))
    for i in range(Num2):
        Array2.append(int(input(f"Enyer {i} elemnet of Array2:")))
    Final_Array=Array2+Array1
    for i in range(len(Final_Array)):
        for j in range(0,len(Final_Array)-1-i):
            if Final_Array[j]>Final_Array[j+1]:
                Final_Array[j],Final_Array[j+1]=Final_Array[j+1],Final_Array[j]
    print("Final sorted array after concatination of two array:",Final_Array)""")
Q42_Solution()