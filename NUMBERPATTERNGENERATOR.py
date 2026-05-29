n=int(input("ENTER YOUR PREFERRED NUMBER: "))
print("\n 1.RIGHT TRIANGLE WITH STARS")
for i in range(1,n+1):
    print("*" * i)


print("2.INVERTED TRIANGLE OF NUMBERS")
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

print("\n 3.PASCAL'S TRIANGLE")
triangle=[]
for i in range(n):
    row=[1]*(i+1)
    for j in range(1,i):
        row[j]=triangle[i-1][j-1]+triangle[i-1][j]
    triangle.append(row)
for row in triangle:
    for value in row:
        print(value,end=" ")
    print()


print("\n4.PRIME NUMBERS TILL", n)

for num in range(2, n + 1):

    for i in range(2, num):
        if num % i == 0:
            break

    else:
        print(num, end=" ")
