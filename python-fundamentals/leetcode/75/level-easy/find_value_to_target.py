nums = [1,2,3,1]
k = 3
# nums = [1,2,3,1,2,3]
# k = 2
seen={}
found=False
for i in range(len(nums)):
    if nums[i] in seen and i-seen[nums[i]]<=k:
      seen[nums[i]]=i
      found=True
      break
    seen[nums[i]]=i
if found==True:
  print(True)
else:
  print(False)

