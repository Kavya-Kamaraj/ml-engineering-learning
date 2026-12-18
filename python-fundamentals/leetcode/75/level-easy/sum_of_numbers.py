input_list=[1,2,3,7,5]
target=12
for i in range(len(input_list)):
  for j in range(i+1,len(input_list)):
    if input_list[i]+input_list[j]==target:
      print(i,j)
    else:
      continue
    for k in range(j+1,len(input_list)):
      if input_list[i]+input_list[j]+input_list[k]==target:
        print(i,k)
      else:
        continue
      for l in range(k+1,len(input_list)):
        if input_list[i]+input_list[j]+input_list[k]+input_list[l]==target:
          print(i,l)


  