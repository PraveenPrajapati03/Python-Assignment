# Q1
number = str(int(input("Enter number:")))
target = str(int(input("Enter number:")))
found = False
for i in range(len(number)-len(target)+1):
    a = 0
    while a < len(target) and number[i+a] == target[a]:
        a += 1
    if a == len(target):
        found = True
        break
if found:
    print("Caught")
else:
    print("Escaped")

# Q2
s = input("Enter string:")
for i in range(len(s)):
    if s[i].isalpha():
        print(s[i]*int(s[i+1]),end="")

# Q3
length = int(input("Enter len of string:"))
s = input("Enter string:")
first = s[:int(length/2)]
second = s[int(length/2):]
l=0
r=len(first)-1
while l<=r:
    if first[l]!=first[r] and second[l]!=second[r]:
        print("no")
        break
    l+=1
    r-=1
else:
    print("yes")

# Q4
s=input("Enter string:")
m=0
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        if sub==sub[::-1]:
            if m<len(sub):
                m=len(sub)
print(m)

# Q5
s=input("Enter string:").split()
for i in range(len(s)-1,-1,-1):
    print(s[i],end=" ")