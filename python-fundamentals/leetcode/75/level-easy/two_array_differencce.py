nums1 = [1,2,3]
nums2 = [2,4,6] 
m1=set(nums1)
m2=set(nums2)
op1=list(m1-m2)
op2=list(m2-m1)
final=[op1,op2]

print(final)