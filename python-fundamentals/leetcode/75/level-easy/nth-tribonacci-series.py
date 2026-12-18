series=[0,1,1]
t=3
n=25
for i in range(3,n+1):
    series.append(series[i-1]+series[i-2]+series[i-3])
print(series[n])