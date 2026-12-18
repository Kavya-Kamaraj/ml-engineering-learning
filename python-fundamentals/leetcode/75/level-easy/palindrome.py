arr = [1, 2, 3, 2, 1]
found=False
var = 0
last=len(arr)-1
arr[last]
for i in range(len(arr)):
  if arr[i]==arr[last]:
    last-=1   
    found=True
  else:
    found=False
    break

if found==False:
  print(False)
else:
    print(True)

