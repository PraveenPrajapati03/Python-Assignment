# # Q1
# s=input("Enter string:")
# letters=0
# for i in s:
#     if i.isalpha():
#         letters+=1
# print("Letters =",letters)

# # Q2
# p=input("Enter string:")
# digit=0
# space=0
# for i in p:
#     if i.isdigit():
#         digit+=1
#     if i.isspace():
#         space+=1
# print("Digits =",digit)
# print("Spaces =",space)

# # Q3
# s=input("Enter string:")
# target=input("Enter targeted letter:")
# count=s.count(target.lower())
# print("Count =",count)

# # Q4
# str=input("Enter string:")
# count=0
# for i in str:
#     if i.lower() in "aeiou":
#         count+=1
# print("Vowels =",count)

# # Q5
# str=input("Enter string:")
# count=0
# for i in str:
#     if i.lower() not in "aeiou" and i.isalpha():
#         count+=1
# print("Consonants = ",count)

# # Q6
# s=input("Enter string:")
# lower=0
# upper=0
# for i in s:
#     if i.islower():
#         lower+=1
#     elif i.isupper():
#         upper+=1
# print("Uppercase =",upper)
# print("Lowercase =",lower)

# # Q7
# s=input("Enter string:")
# c=0
# v=0
# for i in s:
#     if i.lower() not in "aeiou" and i.isalpha():
#         c+=1
#     if i.lower() in "aeiou":
#         v+=1
# print("Vowels =",v)
# print("Consonants =",c)

# # Q8
# s=input("Enter string:")
# lower=0
# upper=0
# for i in s:
#     if i.islower():
#         lower+=1
#     elif i.isupper():
#         upper+=1
# print("Uppercase =",upper)
# print("Lowercase =",lower)

# # Q9
# numbers=list(map(int,input("Enter list numbers:").split()))
# print("Total =",sum(numbers))

# # Q10
# numbers=list(map(int,input("Enter list numbers:").split()))
# e=0
# o=0
# for i in numbers:
#     if i%2==0:
#         e+=1
#     else:
#         o+=1
# print("Even =",e)
# print("Odd =",o)

# # Q11
# numbers=list(map(int,input("Enter list numbers:").split()))
# target = int(input("Enter targeted number:"))
# print("Count =",numbers.count(target))

# # Q12
# numbers=list(map(int,input("Enter list numbers:").split()))
# print("Highest =",max(numbers))
# print("Lowest =",min(numbers))
# print("Difference =",max(numbers)-min(numbers))

# # Q13
# numbers=list(map(int,input("Enter list numbers:").split()))
# print("Most visitors =",max(numbers))
# print("Days =",numbers.count(max(numbers)))

# # Q14
# numbers=list(map(int,input("Enter list numbers:").split()))
# print("Lowest price =",min(numbers))
# print("Tickets =",numbers.count(min(numbers)))

# # Q15
# numbers=list(map(int,input("Enter list numbers:").split()))
# print("Longest jump = ",max(numbers))
# print("Count = ",numbers.count(max(numbers)))

# # Q16
# numbers=list(map(int,input("Enter list numbers:").split()))
# print("Fastest time =",min(numbers))
# print("Count =",numbers.count(min(numbers)))

# # Q17
# numbers=set(map(int,input("Enter list numbers:").split()))
# print(*sorted(numbers))

# # Q18
# cities = set(map(str,input("Enter list of cities:").split()))
# print("Cities =",len(cities))

# # Q19
# numbers=set(map(int,input("Enter list numbers:").split()))
# seat=int(input("Enter seat number:"))
# if seat in numbers:
#     print("Booked")
# else:
#     print("Not booked")

# # Q20
# barcodes = list(map(int, input("Enter barcode numbers:").split()))
# unique = set(barcodes)
# repeat_scans = len(barcodes) - len(unique)
# print("Repeat scans =", repeat_scans)

# # Q21
# p1=set(map(str,input("Enter hobbies:").split()))
# p2=set(map(str,input("Enter hobbies:").split()))
# print("Shared hobbies = ",len(p1&p2))

# # Q22
# p1=set(map(int,input("Enter hobbies:").split()))
# p2=set(map(int,input("Enter hobbies:").split()))
# print("Guests =",len(p1|p2))

# # Q23
# record=set(map(int,input("Enter reader times:").split()))
# print("Readers = ",len(record))

# # 24
# parcel_id=set(map(int,input("Enter parcels ids:").split()))
# id=int(input("Enter parcel id:"))
# if id in parcel_id:
#     print("Ready")
# else:
#     print("Pending")

# # Q25
# names = input("Enter names of students:").split()
# marks = list(map(int, input("Enter marks according students:").split()))
# target = input("Enter targeted student name:")
# my_dict = dict(zip(names, marks))
# print(my_dict.get(target,"Not found"))

# Q26
