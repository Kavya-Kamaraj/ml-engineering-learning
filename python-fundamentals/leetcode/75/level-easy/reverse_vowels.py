s = "IceCreAm"
new_list=[]
vowels=['a','e','i','o','u']
reversed_string=s[::-1]
for i in s:
  lower=i.lower()
  if lower in vowels:
    #check
    for l,j in enumerate(reversed_string):
      lowerj=j.lower()
      if lowerj in vowels:
        new_list.append(j)
        #update the reversed_string
        reversed_string=reversed_string[l+1:]    
        break  
  else:
    new_list.append(i)
  
print(new_list)
final=" ".join(new_list)
print(final)