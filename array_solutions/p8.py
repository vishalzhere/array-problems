#sum of 2 elements in array equal to target 

def twosum(nums, target):

    hashmap = {}

    for i in range(len(nums)):

        complement = target - nums[i]

        if complement in hashmap:

            return [hashmap[complement],i]
        
        hashmap[nums[i]] = i 


nums = [1,2,3,4,5,6,7,7]
target = 14

print(twosum(nums, target))