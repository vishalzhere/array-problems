#move zeros to end 

def movezero(nums):

    st = 0 
    for i in range(len(nums)):

        if nums[i]!=0 and nums[st]!=0:
            st+=1

        elif nums[i]!=0 and nums[st]==0:
            nums[i],nums[st] = nums[st],nums[i]
            st+=1

    
    return nums
    



a = [0,1,0,2,3,0,8,3,5,0,0]
print(movezero(a))