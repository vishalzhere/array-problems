# remove duplocates from an array

def removedup(nums):

    if len(nums)==0:
        return 0
    
    st = 0 
    n = len(nums) 
    i = 1

    for i in range(len(nums)):

        if nums[st]!=nums[i]:
            nums[st+1] = nums[i]
            st+=1

    return st+1

print(removedup(nums=[1,1,3,4,5,6,6,7,8,9,9]))
