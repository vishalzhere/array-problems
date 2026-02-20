#find leaders in an array


def leaders(arr):
        
        n = len(arr)
        ans=[]
        max_right = arr[-1]
        ans.append(arr[-1])
        for i in range(n-2,-1,-1):
            
            if arr[i]>=max_right:
                max_right = arr[i]
                ans.append(arr[i])
                
        ans.reverse()
           
        return ans 

arr = [10, 4, 2, 4, 1]
print(leaders(arr))