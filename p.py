def solution(A, B):
    row1=len(A)
    row2=len(B)

    column1=len(A[0])
    column2=len(B[0])
    C=[[0]*column1 for i in range(row1)]


    for i in range(row1):
        for j in range(column1):
            C[i][j]=(A[i][j]+B[i][j])
            
    return C


    
