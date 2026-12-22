#def solution(s, n):
s=["sun", "bed", "car"]
n=1

result=""
Answer=""
Repeatation_number=[]
for i in range(len(s)):
    result += s[i][n]
result=sorted(result)



print(result)

for i in range(len(result)):
    for j in range(len(s)):
        if i==len(result):
            break 
        if result[i] == s[j][n] and result[i]!=result[i+1]:
            Answer += s[j]+" "
        elif result[i] == s[j][n] and result[i] ==result[i+1]:
            if result[i]>result[i+1]:
                Answer += s[j]+" "
            else:
                Answer += s[j+1]+s[j]+" "

 
#Answer=Answer.split()
#Answer = list(dict.fromkeys(Answer))           
            
print(Answer)
     


