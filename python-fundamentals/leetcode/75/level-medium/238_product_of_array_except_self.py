'''product of array except self
leetcode problem: 238. Product of Array Except Self
link:https://leetcode.com/problems/product-of-array-except-self/submissions/2219540366
method 1
Time complexity and space complexity is O(n) and O(1) respectively.'''
nums = [1,2,3,4]
new_list = []
leftside=1
for i in range(len(nums)):
    new_list.append(leftside)
    leftside *= nums[i]
    
    
rightdiv=1

for k in range(len(nums)-1,-1,-1):
    new_list[k] = new_list[k] * rightdiv
    rightdiv *= nums[k]


print(new_list)