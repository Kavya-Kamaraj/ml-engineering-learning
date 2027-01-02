'''leetcode 17. Letter Combinations of a Phone Number
level-medium
Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.
A mapping of digit to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.'''
digit_to_letters = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
digits="234"
digits = list(int(digit) for digit in digits)
if all(digit in range(2, 10) for digit in digits):
    results=[]
    if len(digits)>1:
        for digit in digits:
                letters=digit_to_letters.get(str(digit))
                results.append(letters)
        #figured the above logics out by myself
        combinations=[""]
        for word in range(len(results)):
            temp=[]
            #was struggling with two for loops understood i need another for loop but to combine things something was missing

            for prefix in combinations:
                 #here comes combination the middle loop "a prefix to combine with the letters of the next digit"
                 for letter in results[word]:
                      #this loop is mand i figured that i need to access all char by char but i need to combine them with the prefix so i can get all combinations
                      temp.append(prefix+letter)
            combinations=temp
        print(combinations)
    else:
        letters=digit_to_letters.get(str(digits[0]))
        combinations=list(letters)

print(combinations)
