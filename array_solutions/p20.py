#Rotate array left

def rotateArr(self, arr, d):
        n = len(arr)
        d=d%n
        
        arr[:] = arr[d:] + arr[:d]
        
        return arr


nums = [1,2,3,4,5,6,7]
print(rotate_left(nums,2))