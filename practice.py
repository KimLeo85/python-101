a = [[60, 50], [30, 70], [60, 30], [80, 40]]
matrix=[]
B=[]
print(a)
matrix.append(max(a).copy())

for i in range(len(a)):
    a[i].reverse()
    print(a)
    A= max(a).copy()
    matrix.append(A)
print(matrix)
