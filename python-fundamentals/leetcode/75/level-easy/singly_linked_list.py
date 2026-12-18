head = [1,2,3,4,5]
# Output: [5,4,3,2,1]
# for i in range(len(head)-1,-1,-1):
#     print(head[i],end=' ')
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# tree=ListNode(1)
# tree.next=ListNode(2)
# tree.next.next=ListNode(3)
# print(tree.val)
# print(tree.next.val)
# print(tree.next.next.val)
# for i in range(len(head)):
#     print(tree.val)
#     tree=tree.next

class linked_list:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next
start=linked_list(head[0])
current=start

for i in range(1,len(head)):    
    current.next=linked_list(head[i])
    current=current.next
    # print(current.data)

temp=start

while temp!=None:
    print(temp.data)
    temp=temp.next


