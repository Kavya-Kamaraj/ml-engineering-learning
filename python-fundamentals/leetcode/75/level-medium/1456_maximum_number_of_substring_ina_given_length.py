''' 1456. Maximum Number of Vowels in a Substring of Given Length
Given a string s and an integer k, return the maximum number of vowel letters in any substring of s with length k.'''
s = "abciiidef"
#trial 1 
k = 3
vowels=['a','e','i','o','u']
current_count=0
for i in range(0,len(s)-k+1):
    new=s[i:i+k]
    count=0
    for j in new:
        if j.lower() in vowels:
            count+=1
    current_count=max(current_count,count)

# Find the maximum number of vowels in any substring of length k
print(current_count)


#--------------------------FINAL--------------------------- 
'''understanding:
- Use a sliding window approach to efficiently calculate the number of vowels in each substring of length k.
- Initialize the count for the first substring.
- For each subsequent substring, update the count by removing the contribution of the outgoing character and adding the contribution of the incoming character.
'''
s = "abciiidef"
k = 3
# s = "aeiou"
# k = 2
# s = "leetcode"
# k = 3
vowels=['a','e','i','o','u']
first_sub=s[0:k]
outgoing_count=sum(1 for char in first_sub if char.lower() in vowels)
current_count=0
incoming_count=0
count=outgoing_count
current_count=max(current_count,count)
for i in range(1,len(s)-k+1):
    incoming_sub=s[i:i+k]
    outgoing_char=s[i-1]
    incoming_char=s[i+k-1]
    if incoming_char.lower() in vowels:
        incoming_count=1
    else:
        incoming_count=0

    if outgoing_char.lower() in vowels:
        outgoing_count=1
    else:
            outgoing_count=0
    count=count-outgoing_count+incoming_count
   
    current_count=max(current_count,count)
    
    # Find the maximum number of vowels in any substring of length k
print(current_count)


    #  A B C  OUTGOING + INCOMING B C I
    