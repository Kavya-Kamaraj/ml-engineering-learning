#FIND THE HEIGHEST ALTITUDE
#first discover
altitude =0
gain = [-4,-3,-2,-1,4,3,2]
new_gains=[]
output=altitude
for i in gain:
  #considering altitude as previous altitude
  if output < altitude+i:
    output=altitude+i
  #else
  altitude=altitude+i

print(output)