nums = [1,12,-5,-6,50,3]
k = 4
# nums = [5]
# k = 1
# Output: 12.75000
import statistics
new_list=[]
current_window=sum(nums[0:k])
max_sum=current_window
for i in range(k,len(nums)):
    
    current_window+=nums[i]-nums[i-k]
    max_sum=max(max_sum,current_window)
old_window=max_sum/k
print(old_window)
