#minimum and maximum element 

def max_element(arr):

    n = len(arr)
    max_ele = arr[0]
    for i in range(n-1):
        max_ele = max(arr[i+1],max_ele)

    return max_ele

def min_element(arr):

    n = len(arr)
    min_ele = arr[0]
    for i in range(n-1):
        min_ele = min(min_ele,arr[i+1])

    return min_ele

arr = [2,5,2,8,13,6]
print("maximum element",max_element(arr))
print("minimum element",min_element(arr))