''' leetcode 1679. Max Number of K-Sum Pairs
Given an integer array nums and an integer k, return the maximum number of unique k-sum pairs in the array.
A k-sum pair is a pair of numbers from the array whose sum equals k.
Example 1:but there is a loophole here which will make the loop skips the next element after the first pop'''
nums=[1,2,3,4]
nums=[3,5,1,5]
nums=[2,5,4,4,1,3,4,4,1,4,4,1,2,1,2,2,3,2,4,2]
nums=[3,1,3,4,3]

count=0
k=3
new_list=[]
for i in range(len(nums)):
  for j in range(i+1,len(nums)):
    if nums[i]+nums[j] == k:
      nums_c+=1

      nums.pop(j)
      nums.pop(i)
print(nums)
print(nums_c)
'''trial 2: using set to keep track of the numbers already used in pairs'''
nums_dict=set()
for num in nums:
    difrn=k-num
    if difrn in nums:
        if num not in nums_dict and difrn not in nums_dict:
            count+=1
            nums_dict.add(num)
            nums_dict.add(difrn)
        # else:
        #     nums_dict.add(num)
        #     nums_dict.add(difrn)
print(count)
'''trial 3: using set to keep track of the numbers already used in pairs'''
nums_dict=set()
for num in nums:
    difrn=k-num
    if difrn in nums_dict:
        count+=1
        nums_dict.remove(difrn)
    else:
        nums_dict.add(num) 
print(count)
'''trial 4: '''
nums_dict={}
for num in nums:
    difrn=k-num
    if difrn in nums_dict:
        count+=1
        del nums_dict[difrn]
    else:
        nums_dict[num] = nums_dict.get(num, 0) + 1
print(count)

#---------------------------------------- FINAL -------------------------------
#comment all above trials to run the final version
'''trial 5: using dictionary to keep track of the numbers already used in pairs
final version
understanding:
    - set will not work if there are duplicates in the array, because it will only keep one instance of each number
    - dictionary will work because it will keep track of the count of each number
    - if the difference is in the dictionary, we can form a pair and decrement the count of that number in the dictionary
    - if the count of that number becomes 0, we can remove it from the dictionary
    '''
nums_dict={}
for num in nums:
    difrn=k-num
    if difrn in nums_dict:
        count+=1
        nums_dict[difrn] -= 1
        if nums_dict[difrn] == 0:
            del nums_dict[difrn]
    else:
        nums_dict[num] = nums_dict.get(num, 0) + 1
print(count)


