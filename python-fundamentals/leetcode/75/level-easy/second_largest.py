input_list = [10, 5, 8, 20, 15]
first_largest_not_match=[]
target=input_list[0]
for i in range(len(input_list)):
    if input_list[i]>target:
        target=input_list[i]
        # first_largest_not_match.append(target)
        # print(second_larget)
        print(target)
        continue
    else:
        if input_list[i] not in first_largest_not_match:
            first_largest_not_match.append(input_list[i])
        # pass

new_target=first_largest_not_match[0]
for i in range(len(first_largest_not_match)):
    if first_largest_not_match[i] > new_target:
        new_target=first_largest_not_match[i]
        print(new_target)
print(first_largest_not_match)
print(target)
print(new_target)