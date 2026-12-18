import random
def guess(num:int):
  pick=random.randint(1,num)
  if num==pick:
    return 0
  elif num>=pick:
    return -1
  elif num<=pick:
    return 1

num=5
guessbot=guess(num)
if guessbot == 0:
   print(f'found guess{num}')
elif guessbot == -1:
  num-=1
  guessbot=guess(num)
elif guessbot == 1:
   num+=1
   guessbot=guess(num)


