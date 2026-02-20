#Find Peak Element

def findPeakElement( nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        for i in range(len(nums)):

            n= len(nums)

            if n == 1: 
                return 0
            if i == 0 and nums[i]>nums[i+1]:
                return i
            elif i==n-1 and nums[i]>nums[i-1]:
                return i
            elif nums[i] > nums[i+1] and nums[i] > nums[i-1]:
                return i

        return 0

nums = [1,2,4,5,3,2,6,8]
print("peak element at index:",findPeakElement(nums))
        