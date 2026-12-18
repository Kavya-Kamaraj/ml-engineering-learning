import math
# str1 = "ABCABC"
# str2 = "ABC"
# str1 = "LEET"
# str2 = "CODE"
str1 = "AAAAAB"
str2 = "AAA"

#find the gcd = value
#use the value to add multiple times to match the inputs
#eg gcd 3 w1=abcabc and w2 abc
#use 3 to repeat multiple times to chech the w1 replicates even for w2 if it matches cool
#so conditions
#if len(w1)=6
#value = 6- straightway check if 

gcd=math.gcd(len(str1), len(str2))

str1_sli=str1[:gcd]

if str1 + str2 == str2 + str1:
    print('common string found')
    print(str1_sli)
else:
    print('no common string found')