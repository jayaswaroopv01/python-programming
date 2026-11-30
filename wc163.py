j=10
fib=[]
for k in range(j):
    fib.append(0)
fib[0]=0
fib[1]=1
for k in range(j-2):
    fib[k+2]=fib[k+1]+fib[k]
print(fib)