input="banana"

total_list={}
for i in input:
  count=0
  var=i
  for j in input:
    if var == j:
      count +=1
  total_list[var]=[count]

total_list