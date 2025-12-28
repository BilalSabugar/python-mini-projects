n = str(input("Enter a number: "))
l = len(n)
a = ''

for i in range(l):
    c = n[l-1-i]
    a = a+c
    
print(int(a))