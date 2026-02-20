#Find Majority Element

def majorityElement(nums):
        
    cand = None
    count = 0 

    for num in nums:
        if count == 0:
            cand = num
            
        if num == cand:
            count+=1
        else:
            count-=1

    return cand
        
nums = [1,2,3,2,2,4,2,2]
print(majorityElement(nums))