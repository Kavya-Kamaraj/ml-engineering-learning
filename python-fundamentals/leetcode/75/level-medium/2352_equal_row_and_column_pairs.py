'''leetcode 75: Medium
2352. Equal Row and Column Pairs
Given an m x n matrix, return the number of special positions in the matrix.
A position (i,j) is called special if matrix[i][j] == 1 and all other elements in row i and column j are 0 (rows and columns are 0-index'''

# grid = [[3,2,1],[1,7,6],[2,7,7]]
grid = [[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]]
count=0
for i in range(len(grid)):
    for j in range(len(grid[i])):
        found=True
        for k in range(len(grid)):
            if grid[i][k]!=grid[k][j]:
                found=False
                break
        if found==True:
            count+=1
               
print(count)
  # if grid[i][j]==grid[j][i]:
        #   print(f'{grid[i][j]}{grid[j][i]}')
        #   found=True
         # print(f'{grid[i][k]}{grid[k][j]}')
                    # if not matched any one number come out of the loop and break
                    # else:
                    #     break
              
                # if found==True:
                #     count+=1
          
# [0][0]=[0][0]  3=3  [i][j]=[i][j]
# [0][1]=[1][0]  2=1  [i][j]=[j][i]
# [0][2]=[2][0]  1=2  [i][j]=[j][i]

# [0][0]=[0][1]  3=2  [i][j]=[i][j]
# [0][1]=[1][1]  2=7  [i][j]=[j][i]
# [0][2]=[2][1]  1=7  [i][j]=[j][i]

# [0][0]=[0][2]  3=1  [i][j]=[i][j]
# [0][1]=[1][2]  2=6  [i][j]=[j][i]
# [0][2]=[2][2]  1=7  [i][j]=[j][i]

# [i][j]=[i][j]
# [i][j]=[j][i]
# [i][j]=[j][i]