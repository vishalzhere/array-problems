# Find the Longest Consecutive Sequence

def longestConsecutive(nums):
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num-1 not in num_set:
                current = num
                length = 1 
                while current+1 in num_set:
                    current+=1
                    length+=1
                
                longest = max(longest,length)

        return longest
nums = [0,3,7,2,5,8,4,6,0,1]
print(longestConsecutive(nums))