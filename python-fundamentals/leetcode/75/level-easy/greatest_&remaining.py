# candies = [2,3,5,1,3]
# extraCandies = 3
# candies = [4,2,1,1,2]
# extraCandies = 1
candies = [12,1,12]
extraCandies = 10
# Output: [true,true,true,false,true] 
# Explanation: If you give all extraCandies to:
# - Kid 1, they will have 2 + 3 = 5 candies, which is the greatest among the kids.
# - Kid 2, they will have 3 + 3 = 6 candies, which is the greatest among the kids.
# - Kid 3, they will have 5 + 3 = 8 candies, which is the greatest among the kids.
# - Kid 4, they will have 1 + 3 = 4 candies, which is not the greatest among the kids.
# - Kid 5, they will have 3 + 3 = 6 candies, which is the greatest among the kids.


#loop thrgh each values 
#add each i+extra 
#get the max value of the list
#check each value if it is greater than or equal to the max value
#if yes then append true else false


final_list=[]
for i in range(len(candies)):
    if candies[i]+extraCandies >= max(candies):
        final_list.append(True)
    else:
        final_list.append(False)

print(final_list)