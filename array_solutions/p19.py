#find subarray with given sum

def subarraySum( arr, target):
        start = 0
        curr_sum = 0
        
        for end in range(len(arr)):
            curr_sum += arr[end]
            
            while curr_sum > target:
                curr_sum -= arr[start]
                start += 1
                
            if curr_sum == target:
                return (start+1, end+1)
                
        return [-1]


arr= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 15

print(subarraySum(arr,target))
