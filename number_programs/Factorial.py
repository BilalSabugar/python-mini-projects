def fac(i):
    x = 1
    while i > 1:
        x = (x)*(i-1)
        i -= 1
    return x
    

print("Factorial is", fac(int(input("Enter a number: "))+1))