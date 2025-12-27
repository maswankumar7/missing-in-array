def missing_num(arr):
    n=len(arr)
    n=n+1
    totalsum=(n*(n+1))/2
    sum=0
    for i in range(len(arr)):
        sum+=arr[i]
    return totalsum-sum
arr=list(map(int,input().split()))
print(missing_num(arr))
    
        