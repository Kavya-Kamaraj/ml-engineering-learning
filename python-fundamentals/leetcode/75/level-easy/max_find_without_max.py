input_list = [-5, -2, -10, -1]
target=-10
#   print(target)
for i in range(len(input_list)):# range 0 to 5 - 4,9,2,15,7
#   new_target=input_list[i]
#   for j in range(i,len(input_list)):# 0 to 5 - 4,9,2,15,7
  if input_list[i]>target:#4>4 wrong
    target=input_list[i]
    print(target)
    continue
#   new_target=target
# target=new_target
print(target)