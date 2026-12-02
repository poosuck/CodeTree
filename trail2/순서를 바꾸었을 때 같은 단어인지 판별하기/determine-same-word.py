word1 = list(input())
word2 = list(input())

word1.sort()
word2.sort()
# Please write your code here.
ans = 'Yes'
if len(word1) != len(word2):
    ans = 'No'

else:
    for i in range(len(word1)):
        if word1[i] != word2[i]:
            ans = 'No'
    
print(ans)