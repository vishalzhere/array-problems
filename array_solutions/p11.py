#remove given element

def removeElement( nums, val):
        
    k = 0 
    for i in range(len(nums)):
        if nums[i] != val:
            nums[k] = nums[i]
            k+=1

    return k

a = [1,2,2,3,7,1,9,9,2,5,6,2]
k = removeElement(a,2)
print("modified array is",a[:k])