head_list=[5,15,20]
class linked_list:
  def __init__(self,data,next=None):
    self.data=data
    self.next=next

start=linked_list(head_list[0]) 
current=start # reasigning to a current node to hold the conenction

for i in range(1,len(head_list)): #starting from next number index 1 to len
    current.next=linked_list(head_list[i]) #connecting next node
    current=current.next #moving to next node

prev=None
current=start # reasigning to a current node to hold the conenction

while current!=None:
   next_node=current.next
   current.next=prev
   prev=current
   current=next_node

temp=prev

while temp!=None:
  print(temp.data)#first printing the first node
  #next moving towards next
  temp=temp.next
