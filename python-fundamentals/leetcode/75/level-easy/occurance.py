input_list=[2, 5, 2, 8, 2, 9, 5]
targte=2
count=0
for i,value in enumerate(input_list):
  if value == target:
    count=count+1
  else:
    print('not found')
print(count)