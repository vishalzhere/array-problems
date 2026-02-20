#Find Maximum Difference (j > i)

def maxDistance(arr):
    n = len(arr)
        
    LMin = [0] * n
    RMax = [0] * n
        
    LMin[0] = arr[0]
    for i in range(1, n):
        LMin[i] = min(arr[i], LMin[i-1])
        
    RMax[n-1] = arr[n-1]
    for j in range(n-2, -1, -1):
        RMax[j] = max(arr[j], RMax[j+1])
        
    i = j = 0
    maxDiff = -1
        
    while i < n and j < n:
        if LMin[i] <= RMax[j]:
            maxDiff = max(maxDiff, j - i)
            j += 1
        else:
            i += 1
        
    return maxDiff

arr =[1,2,3,4,6,-2,-7]
print(maxDistance(arr))