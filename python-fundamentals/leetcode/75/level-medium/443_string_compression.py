'''
leetcode problem: 443. String Compression
link:https://leetcode.com/problems/string-compression/description/?envType=study-plan-v2&envId=leetcode-75
method 1
Time complexity and space complexity is O(n) and O(1) respectively- not yet decided -inprogress.
'''

##Input: chars = ["a","a","b","b","c","c","c"]
##Output: 6

chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
#first lets create a variable to keep track of the current character and its count
current_char = chars[0]
count = 1
#now we will iterate through the list and check if the current character is the same as the next character
##method1'
write=0
for x in range(1,len(chars)):
    if chars[x]==current_char:
        count+=1
    else:
        chars[write]=current_char
        write+=1
        if count>1:
            for c in str(count):
                chars[write]=c
                write+=1            
        current_char=chars[x]  
        count=1
        # write+=1
chars[write]=current_char
write+=1
if count>1:
    for c in str(count):
        chars[write]=c
        write+=1
print(write)
