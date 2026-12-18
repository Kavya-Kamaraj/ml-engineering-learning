nums = [4,1,2,1,2]
nums.sort()
n1=set(nums)
dict1={}
count=0
#method 1
# for i in nums:
#     if i in n1:
#         dict1[i]=dict1.get(i,0)+1
# for i in dict1:
#     if dict1[i]==1:
#         print(i)
#         break

#method 2
for i in nums:
    if i in dict1:
        dict1[i]+=1
    else:
        dict1[i]=1
for i in dict1:
    if dict1[i]==1:
        print(i)
        break

#o(1) space complexity XOR method
# temp = 0

# for num in nums:
#     temp = temp ^ num

# print(temp)