#second largest element 

def sec_largest(arr):

    lar = arr[0]
    sec = -1

    for i in range(len(arr)-1):

        if arr[i+1] > lar :
             sec = lar
             lar = arr[i+1]

    return sec

arr = [1,2,3,4,5,6,7,4]
print("second largest element is:" , sec_largest(arr))

brr =  [10,10,10]
print(sec_largest(brr))