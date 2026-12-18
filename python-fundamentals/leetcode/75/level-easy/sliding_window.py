# k='abcde'
# target='ace'
k = "axcbde"
target = "a"
# target=""
# k="ahbgdc"




current=""
pos=0
found=False
if len(target)==0:
    print(True)
else:
    for i in range(len(k)):
        if pos==len(target):
            break
        if k[i]==target[pos]:
            pos+=1
            current+=k[i]
        
    if pos==len(target):
        print(True)
    else:
        print(False)

    

