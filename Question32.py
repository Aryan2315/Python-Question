def Q32_Solution():
    print('32.Find average of all the element in an array')
    Array=[]
    N_element=int(input("👆👆 Enter number of element in array:"))
    for i in range (N_element):
        A=int(input("\n👆👆 ENTER YOUR ELEMNT IN ARRAY:"))
        Array.append(A)
    Sum=0
    for i in Array:
        Sum+=i
    print(f"\n✅✅ Average of Array:{Sum/N_element}")

    print('''\n\n Q32 Solution\n
          Array=[]
    N_element=int(input("👆👆 Enter number of element in array:"))
    for i in range (N_element):
        A=int(input("\n👆👆 ENTER YOUR ELEMNT IN ARRAY:"))
        Array.append(A)
    Sum=0
    for i in Array:
        Sum+=i
    print(f"\n✅✅ Average of Array:{Sum/N_element}")''')
Q32_Solution()