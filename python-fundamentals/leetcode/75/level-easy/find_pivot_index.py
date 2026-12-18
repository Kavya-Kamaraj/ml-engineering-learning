nums= [0,0]
left_side=0
total_sum=sum(nums)
found=False
for i,current in enumerate(nums):
  right_side=total_sum-left_side-current
  if left_side==right_side:
      output=i  
      found=True
      break
  left_side=left_side+current
if found==False:
    output=-1
else:
    output=output
print(output)
 