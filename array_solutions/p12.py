# find the missing number

def missingNumber(nums):
        
        n = len(nums)
        total_sum = n*(n+1)/2
        sum = 0 

        for i in range(n):
            sum+=nums[i]

        return (total_sum - sum)

nums = [0,9,1,7,2,6,3,5,4]
print(missingNumber(nums))