# l=[1,2,2,1,1,3]
# l=[-3,0,1,-3,1,1,1,-3,10,0]
# l=[1,2]
l=[1,2,2,1,1,3]
new=set(l)
dict1={}
found=False
for i in range(len(l)):
    count=1
    if l[i] in dict1:
       count+= dict1[l[i]]
    
    dict1[l[i]]=count
occ_uq=set()
for val in dict1.values():
   occ_uq.add(val)
if len(dict1.values())==len(occ_uq):
  print(True)
else:
  print(False)
