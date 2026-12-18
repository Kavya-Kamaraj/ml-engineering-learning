request=[]
ping=int(input())
request.append(ping)
t1=ping-3000
count=0
for i in request:
  if t1<=i>=ping:
    count+=1
print(request)
print(count)