def Q99_Solution():
    print('Q99.Print all the Sunny number between m an d n')
    import math

    m = int(input("⤴️ ⤴️ ⤴️ Enter starting number: "))
    n = int(input("⤴️ ⤴️ ⤴️ Enter ending number: "))
    Sunny=[]
    for i in range(m, n + 1):
        root = int(math.sqrt(i + 1))
        if root * root == i + 1:
            Sunny.append(i)
    print("✅✅✅ Sunny number in given range:",Sunny)

    print('''\n\nQ99 Solution\n
              import math

    m = int(input("⤴️ ⤴️ ⤴️ Enter starting number: "))
    n = int(input("⤴️ ⤴️ ⤴️ Enter ending number: "))
    Sunny=[]
    for i in range(m, n + 1):
        root = int(math.sqrt(i + 1))
        if root * root == i + 1:
            Sunny.append(i)
    print("✅✅✅ Sunny number in given range:",Sunny)''')
Q99_Solution()