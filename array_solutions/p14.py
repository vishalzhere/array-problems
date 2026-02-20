#intersection of two arrays

def intersection(nums1,nums2):

    return list(set(nums1) & set(nums2))

nums1 = [1,2,3,4,5,5]
nums2 = [1,2,4,5,6]
print(intersection(nums1,nums2))