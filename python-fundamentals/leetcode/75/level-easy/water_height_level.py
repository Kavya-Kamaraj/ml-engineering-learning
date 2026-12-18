height = [1,8,6,2,5,4,8,3,7]

left = 0
right = len(height) - 1
max_area = 0
while left<right:
  width= right-left
  height1= min(height[left],height[right])
  final=width*height1
  if final>max_area:
    max_area=final
  if height[left]<height[right]:
    left+=1
  else:
    right-=1
print(max_area)