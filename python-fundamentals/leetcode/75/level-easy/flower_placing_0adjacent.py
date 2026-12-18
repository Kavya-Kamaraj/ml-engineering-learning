flowerbed = [0,0,1,0,0]
n = 1
planted=0
for i in range(len(flowerbed)):

    if flowerbed[i]==0:
        #get previous and adjacent
        val_before = flowerbed[i-1]  if i > 0 else 0
        val_after=flowerbed[i+1]if i<len(flowerbed)-1 else 0
        if val_before == 0 and val_after == 0:
            planted+=1
            #once planted update the flowerbed to 1
            flowerbed[i]=1
if planted >= n:
  print(True)
else:
  print(False)