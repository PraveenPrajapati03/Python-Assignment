# # Q1
# import csv 
# with open("./students.csv","r",encoding="utf-8",newline="") as file:
#     read = csv.DictReader(file)
#     for i in read:
#         print(i["name"],":",i["marks"])

# # Q2
# import csv
# with open("products.csv","w",encoding="utf-8",newline="") as file:
#     write = csv.writer(file)
#     write.writerow(["name","price"])
#     products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]
#     write.writerows(products)

# # Q3
# import csv
# with open("employees.csv","a",encoding="utf-8",newline="") as file:
#     w = csv.writer(file)
#     w.writerow([103, "Amit"])

# # Q4
# import json
# with open("./student.json","r",encoding="utf-8",newline="") as file:
#     read = json.load(file)
#     for i in read:
#         print(f"{i}: {read[i]}")

# # Q5
# import json
# profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
# with open("profile.json","w",encoding="utf-8",newline="") as file:
#     json.dump(profile, file, indent=4, ensure_ascii=False)

# # Q6
# import csv 
# with open("./marks.csv","r",encoding="utf-8",newline="") as file:
#     read = csv.DictReader(file)
#     total=0
#     for i in read:
#         total+=int(i["marks"])
#     print("Total:",total)
#     print("Average:",total/3)

# # Q7
# import csv
# with open("students7.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     passed_students = []
#     for student in reader:
#         if int(student["marks"]) >= 40:
#             passed_students.append(student)
# with open("passed.csv", "w", newline="") as file:
#     writer = csv.DictWriter(file, ["name", "marks"])
#     writer.writeheader()
#     writer.writerows(passed_students)

# # Q8
# import csv
# with open("products8.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     for i in reader:
#         if (i["name"].lower())=="notebook":
#             print(i["name"],":",i['price'])

# # Q9
# import json
# with open("students.json", "r") as file:
#     students = json.load(file)
# if not students:
#     print("No students found")
# else:
#     highest_marks = 0
#     for student in students:
#         if student["marks"] > highest_marks:
#             highest_marks = student["marks"]
#     for student in students:
#         if student["marks"] == highest_marks:
#             print(f'{student["name"]}: {student["marks"]}')

# # Q10
# import json
# with open("inventory.json", "r") as file:
#     products = json.load(file)
# product_id = int(input("Enter product id:"))
# new_quantity = int(input("Enter quentity:"))
# found = False
# for product in products:
#     if product["id"] == product_id:
#         product["quantity"] = new_quantity
#         found = True
#         break
# if found:
#     with open("inventory.json", "w") as file:
#         json.dump(products, file, indent=4)
# else:
#     print("Product not found")

# # Q11
# import csv
# students = []
# with open("students.csv", "r") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         student = {
#             "name": row["name"],
#             "marks": int(row["marks"])
#         }
#         students.append(student)
# import json
# with open("students.json", "w") as file:
#     json.dump(students, file, indent=4)

# # Q12
# import json
# with open("employees.json", "r") as file:
#     employees = json.load(file)
# import csv
# with open("employees12.csv", "w", newline="") as file:
#     writer = csv.DictWriter(file, ["id", "name", "department"])
#     writer.writeheader()
#     writer.writerows(employees)

# # Q13
# import csv
# summary = {}
# with open("employees13.csv", "r") as file:
#     reader = csv.DictReader(file)
#     for employee in reader:
#         department = employee["department"]
#         salary = int(employee["salary"])
#         if department not in summary:
#             summary[department] = {
#                 "count": 0,
#                 "total_salary": 0
#             }
#         summary[department]["count"] += 1
#         summary[department]["total_salary"] += salary
# import json
# with open("summary.json", "w") as file:
#     json.dump(summary, file, indent=4)

# # Q14
# import json
# with open("./results.json","r",newline="") as file:
#     read = json.load(file)
#     data=[]
#     for i in read:
#         total=0
#         result="Pass"
#         for j in i["marks"]:
#             if i["marks"][j]<=40:
#                 result="Fail"
#             total+=i["marks"][j]
#         d={
#             "name":i["name"],
#             "total":total,
#             "average":total/2,
#             "result":result
#         }
#         data.append(d)
# import csv
# with open("report.csv","w",newline="") as f:
#     writer = csv.DictWriter(f,["name","total","average","result"])
#     writer.writeheader()
#     writer.writerows(data)

# Q15
# import json
# with open("./products.json","r",newline="") as products:
#     jread = json.load(products)
# import csv 
# with open("./sales.csv","r",newline="") as sales:
#     cread = csv.DictReader(sales)
#     for i in cread:
        