n = int(input("Enter the number of rows: "))
if n%2 == 0:
    half_dimond = int(n/2)
else:
    half_dimond = int(n/2+1)
space = half_dimond-1
#loop for upper dimond
for i in range (1,half_dimond+1):
    for j in range(1,space+1):
        print(end=" ")
    space = space-1
    num = 1
    for j in range((2*i)-1):
        print(end=str(num))
        num+=1
    print()
space = 1
#loop for lower dimond
for i in range (1,half_dimond):
    for j in range(1,space+1):
        print(end=" ")
    space = space+1
    num = 1
    for j in range(1,2*(half_dimond-i)):
        print(end=str(num))
        num+=1
    print()
