#using a list to check frequency
input="banana"
visited_list=[]
count=0
for i in input:
  if i in visited_list:
    count+=1
    print(f'{i},{count}')
  else:
    visited_list.append(i)
visited_list