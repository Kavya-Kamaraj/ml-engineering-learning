nums = [1,2,3,4]
# # Output: [24,12,8,6]
# import math
# new_list=[]
# for i,v in enumerate(nums):
# #index saving 
#   temp_index=i
#   count=1
#   for j,vl in enumerate(nums):
#      if j!=temp_index:
#       count *=vl
#   new_list.append(count)
# print(new_list)
left_product=1
answer=[1]*len(nums)
for i in range(len(nums)):
    answer[i]=left_product
    left_product*=nums[i]
    right_product=1
for i in range(len(nums)-1,-1,-1):
    answer[i]*=right_product
    right_product*=nums[i]
print(answer)