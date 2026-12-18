# word1 = "abc"
# word2 = "pqr"
# word1 = "ab"
# word2 = "pqrs"
word1 = "abcd"
word2 = "pq"

slicing_done=False
new_track=0
combine=""
#find which word has greater length
if len(word1) > len(word2):
    length_w2=len(word2)
    remaining=word1[length_w2:]
    word1=word1[:length_w2]
    slicing_done=True
elif len(word1) < len(word2):
    length_w1=len(word1)
    remaining=word2[length_w1:]
    word2=word2[:length_w1]
    slicing_done=True
for i in range(len(word1)):
    #loop through same logic as below
    new_word=word1[new_track]+word2[new_track] #added the first alternate 
    new_track+=1
    combine=combine+new_word
if slicing_done==True:
    combine=combine+remaininggcd
    print(combine)


print(combine)