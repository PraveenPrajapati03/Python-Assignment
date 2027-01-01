# Q1
T = int(input("Enter testcases:"))
d = {}
for i in range(T):
    N = int(input("Enter length of string:"))
    S = input("Enter string:")
    d.update({S:N})
for k,v in d.items():
    words={}
    for i in k:
        if i in "wish":
            if i not in words.keys():
                words[i]=1
            else:
                words[i]+=1
    data=words.values()
    print(min(data))

# Q2
s=input("Enter string:")
total=0
for i in s:
    total+=ord(i)-96
print(total)

# Q3
s=input("Enter string:")
total=0
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        if sub[0]==sub[-1]:
            print(sub)
            total+=1
print(total)

# Q4
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
s=input("Enter string:")
count=0
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        if is_prime(len(sub)):
            count+=1
print(count)

# Q5
countries=int(input("Enter number of countries:"))
l=[]
for i in range(countries):
    country=input(f"Enter country whose rank {i+1}:").lower()
    l.append(country)
print(l.index("india")+1)