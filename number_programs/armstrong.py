def ArmChecker():
    n = str(input("Enter a number: "))
    l = len(n)
    m=1
    v= []

    for i in range(l):
            m = int(n[i]) ** l
            v.append(m)
    if sum(v) == int(n):
        print(n, "is an Armstrong number")
    else:
        print(n, "is not an Armstrong number")
        
ArmChecker()