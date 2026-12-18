# cost=[10, 15, 20]
cost=[1,100,1,1,1,100,1,1,100,1]
addd=0
# for i in range(len(cost)-2):#looping through each element in the cost list
#     #again index comes back to ordered loop but we need index to be changed so we can check the next position cost
    
#     if cost[i+1] <=cost[i+2]: #checking condition if 1 move less than 2 moves
#         addd += cost[i] #adding the first position cost to the total cost
#         print('make 1 move')
#         #now i need to move the ith position to the next position and check the cost of the next position
#         i += 1
#     else:
#         print('make 2 move')
#         i+= 2 #just chaning this index its not moving to 2
#         addd += cost[i] #adding the second position cost to the total cost
# print(addd)

start=0
i=start
dp=[0]*len(cost)
dp[0]=cost[0]
dp[1]=cost[1]
for i in range(2,len(cost)):
    dp[i]=cost[i]+min(dp[i-1],dp[i-2])  
print(min(dp[-1],dp[-2]))

# while(i<len(cost)):
#     if i+2<len(cost):
#         if cost[i+1]<=cost[i+2]: #checking condition if 1 move less than 2 moves
#             print('make 1 move')
#             #now i need to move the ith position to the next position and check the cost of the next position
#             i += 1 
#             addd += cost[i] #adding the first position cost to the total cost
#         else:
#             print('make 2 move')
#             i+= 2 #just chaning this index its not moving to 2
#             addd += cost[i] #adding the second position cost to the total cost
            
#     else:#i need to check if it reached top 
#         break
# print(addd)
print(dp)