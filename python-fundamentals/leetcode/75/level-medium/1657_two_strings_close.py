'''leetcode 1657. Determine if Two Strings Are Close
Operation 1: Swap any two existing characters.
For example, abcde -> aecdb
Operation 2: Transform every occurrence of one existing character into another existing character, and do the same with the other character.
For example, aacabb -> bbcbaa (all a's turn into b's, and all b's turn into a's)
You can use the operations on either string as many times as necessary.

Given two strings, word1 and word2, return true if word1 and word2 are close, and false otherwise.
'''
# word1 = "abc"
# word2 = "bca"
word1 = "aab"
word2 = "abb"
count=0
frq1={}
frq2={}
found=False

if len(word1)==len(word2):
    for w1 in word1:
        frq1[w1]=frq1.get(w1,0)+1
    for w2 in word2:
        frq2[w2]=frq2.get(w2,0)+1
    # set(frq1)
    # set(frq2)
    if set(frq1)==set(frq2):
        vl=sorted(frq1.values())
        vl2=sorted(frq2.values())
        if vl==vl2:
            found=True
print(found)
        