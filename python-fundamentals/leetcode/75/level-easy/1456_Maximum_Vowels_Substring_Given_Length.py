# Maximum Number of Vowels in a Substring of Given Length
# s = "aeiou"
# k = 2
s = "leetcode"
k = 3
vowels=['a','e','i','o','u']
#check if its vowels
        #new is a substring  of s so abc in vowels if a == a,e,iou  -yes ,b-no c-no move next ,but when iii sent - i yes ,i yes,i yes but i need a max count ivowel is vowel yes adn i also 
        #use the count function to count the number of vowels in the substring
current_max=0
for i in range(0,len(s)-k+1):
    new=s[i:i+k]
    count=0
    for j in new:
        if j.lower() in vowels:
            count+=1
    current_max=max(current_max, count)


# Find the maximum number of vowels in any substring of length k
print(current_max)
