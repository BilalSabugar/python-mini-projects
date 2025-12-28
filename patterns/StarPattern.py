n = 5

while n>0:
    print("* " * n)
    n -= 1
    
print('\n\n')

while n<8:
    if n%2==1:
        print("* " * n)
    n += 1
    
n = 1

print('\n\n')

while n<6:
    for j in range(n):
        print(j+1,end =" ")
    print()
    n += 1

print('\n\n')

n=5

while n>0:
    for j in range(n,0,-1):
        print(j,end =" ")
    print()
    n -= 1
    
print('\n\n')

for i in range(1, 6):
    char = chr(64 + i)
    print((char + ' ') * i)

