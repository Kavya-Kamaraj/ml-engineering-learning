arr = [4, 2, 7, 2, 5, 4]
visited_list=[]
repeated_list=[]
count_list={}#optional
for i in range(len(arr)):
  count=0
  if arr[i] in visited_list:
    count +=1
    count_list[count]=arr[i]
    repeated_list.append(arr[i])
  else:
    visited_list.append(arr[i])
print(visited_list)
print(repeated_list)
print(count_list)
  