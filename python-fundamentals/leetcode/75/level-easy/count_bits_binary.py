n=5


#   temp=f'{i:0b}'
#   n1=sum(int(i) for i in str(temp))
#   list1.append(n1)
# print(list1)
final=[]
for i in range(n+1):
    list1=[]
    temp=i
    while temp>0:
        rem=temp%2
        list1.append(rem)
        temp=temp//2
    list1.reverse()
    final.append(sum(list1))
print(final)