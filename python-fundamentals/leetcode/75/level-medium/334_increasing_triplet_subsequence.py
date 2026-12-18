'''
DDate: dec-18-12-2026
leetcode problem: 334. Increasing Triplet Subsequence
link:https://leetcode.com/problems/increasing-triplet-subsequence/submissions/2219540366/?envType=study-plan-v2&envId=leetcode-75
method 1
Time complexity and space complexity is O(n^3) and O(1) respectively.
complete brute force approach 
'''
nums=[2,1,5,0,4,6]
found = False
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]<nums[j]:
            print(f'found',nums[i],nums[j])
            for k in range(j+1,len(nums)):
                if nums[j]<nums[k]:
                    if i<j<k and nums[i]<nums[j]<nums[k]:
                        if j-i==1 or k-j==1:
                            print(f'found',nums[i],nums[j],nums[k])
                            found = True
                            break
            if found==True:
                break
    if found==True:
        break
print(found)

'''method 2
Time complexity and space complexity is O(n) and O(1) respectively.
'''

first=nums[0]
second=None
for x in range(1,len(nums)):
    if nums[x]<=first:
        first=nums[x]
    elif second is None or nums[x]<=second:
        second=nums[x]
    else:
        
        print(True)
print(False)
