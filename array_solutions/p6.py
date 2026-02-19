#check if array is  sorted 

def check_sorted(arr):

    for i in range(len(arr)-1):

        if arr[i+1]<arr[i]:
            print("the array is not sorted ")
            return
    print("array is sorted")
    return 

arr = [1,2,3,4,5,7,6,8]
check_sorted(arr)