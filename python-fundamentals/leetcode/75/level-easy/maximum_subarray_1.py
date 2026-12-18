nums = [1,12,-5,-6,50,3]
k = 4
current_window=sum(nums[:k])
max_sum=current_window
for i in range(k,len(nums)):
    current_window+=nums[i]-nums[i-k]
    max_sum=max(max_sum,current_window)
output= max_sum/k
print(output)