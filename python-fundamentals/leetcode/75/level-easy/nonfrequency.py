# s = "leetcode"
# s = "loveleetcode"
s = "aabb"
found=False
new_set=set()
new_tr={}
for i, char in enumerate(s):
    var=char
    count=0
    for j in s:
        if var==j:
            count+=1
    new_tr[char]=count
    if count==1:
        print(f'{char} is not repeated')
        print(f'index of {char} is {i}')
        found=True
        break
if found==False:
    print('All characters are repeated')
    print(-1)
    

        





# for i, char in enumerate(s):
#   if char not in new_set:
#     count=0
#     new_set.add(char)
#   else:
#    count+=1
#   new_tr[i]=count
#   print(f'{count}{i}')
#   for key,values in new_tr.items():
#     if values==1:
#       print(f'{key} is not repeated')


# print(new_set)
# print(new_tr)