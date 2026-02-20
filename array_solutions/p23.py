#Maximum Sum Subarray (Kadane's Algorithm)

def maxSubArray(nums):
    curr_sum = max_sum = nums[0]

    for x in nums[1:]:
        curr_sum = max(x,x+curr_sum)

        max_sum = max(curr_sum,max_sum)

    return max_sum

nums = [-1,2,-3,4,-5,6]
print(maxSubArray(nums))