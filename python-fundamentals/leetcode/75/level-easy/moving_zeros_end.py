nums = [0,1,0,3,12]
# nums = [0,0,1]
# Output: [1,3,12,0,0]
pos=0
for i,j in enumerate(nums):
    if j!=0:
        nums[pos] = nums[i]
        pos+=1
        # nums.remove(j)

print(pos)

for i in range(pos, len(nums)):
    nums[i] = 0
print(nums)