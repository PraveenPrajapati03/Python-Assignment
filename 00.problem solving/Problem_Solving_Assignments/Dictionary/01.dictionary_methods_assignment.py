# Q1
students = {
    "name":"praveen",
    "roll_no":24,
    "course":"cse",
    "city":"nagaur"
}
print(students.keys())
print(students.values())

# Q2
countries = {
    "India": "New Delhi",
    "USA": "Washington, D.C.",
    "France": "Paris",
    "Japan": "Tokyo",
    "Germany": "Berlin"
}
for country, capital in countries.items():
    print(f"The capital of {country} is {capital}")

# Q3
book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
print(book.get("title"))
print(book.get("author"))
print(book.get("price"))
print(book.get("publisher","Not Available"))

# Q4
cart = {
    "Laptop": 1,
    "Mouse": 2,
    "Keyboard": 1,
    "Headphones": 3
}
print("Shopping Cart:", cart)
cart.clear()
print("After clearing:", cart)

# Q5
marks = {
    "Python": 85,
    "JavaScript": 90,
    "Mathematics": 88,
    "English": 78,
    "Computer Science": 95
}
total=sum(marks.values())
h=max(marks.values())
l=min(marks.values())
print("Total:",total)
print("Average:",total/len(marks))
print("Highest:",h)
print("Lowest:",l)

# Q6
products = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Keyboard": 1500,
    "Mouse": 800,
    "Headphones": 2500
}
product_name = input("Enter product name:")
price = products.get(product_name,"Product not found")
print(price)

# Q7
fruits = {"Apple": 120, "Banana": 50, "Mango": 90}
fruit_name = input("Enter fruit name: ")
if fruit_name in fruits.keys():
    print("Fruit found")
else:
    print("Fruit not found")
price = int(input("Enter fruit price: "))
if price in fruits.values():
    print("Price found")
else:
    print("Price not found")

# Q8
employees = {
    "employee1":50000,
    "employee2":45000,
    "employee3":38000,
    "employee4":58000,
    "employee5":30000,
}
count=0
for employee,salary in employees.items():
    if salary>=40000:
        print(employee,":",salary)
        count+=1
print(f"{count} employees earning more than ₹40,000")

# Q9
numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}
print("Keys with even values:")
for key, value in numbers.items():
    if value % 2 == 0:
        print(key)
print("Keys with odd values:")
for key, value in numbers.items():
    if value % 2 != 0:
        print(key)

# Q10
price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
total_revenue = 0
for product in price:
    revenue = price[product] * quantity_sold[product]
    print(product, "Revenue:", revenue)
    total_revenue += revenue
print("Total Revenue:", total_revenue)

# Q11
students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}
for n,d in students.items():
    total=0
    for marks in d.values():
        print(marks)
        total+=marks
    print(f"total marks of {n} is {total} and percentage is {(total/3)}")

# Q12
students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}
result={}
for n,d in students.items():
    total=0
    for marks in d.values():
        total+=marks
    result[n]=total
highest=max(result.values())
for name,t in result.items():
    if t==highest:
        print("Topper:",name,"with total marks is",highest)

# Q13
products = {
    "Pen": 5,
    "Notebook": 15,
    "Bag": 8,
    "Bottle": 20,
    "Pencil": 3
}
print("Products with stock below 10:")
for product, quantity in products.items():
    if quantity < 10:
        print(product, ":", quantity)
total_stock = sum(products.values())
print("Total Stock:", total_stock)

# Q14
contacts = {
    "praveen": "9876543210",
    "jangu": "9876543211",
    "ashok": "9876543212",
    "bhavesh": "9876543213"
}
while True:
    print("\n===== Contact Management System =====")
    print("1. Search a Contact")
    print("2. Show All Names")
    print("3. Show All Contacts")
    print("4. Delete All Contacts")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter contact name: ")
        print("Contact Number:", contacts.get(name, "Contact not found"))
    elif choice == "2":
        print("All Contact Names:")
        for name in contacts.keys():
            print(name)
    elif choice == "3":
        print("All Contacts:")
        for name, number in contacts.items():
            print(name, ":", number)
    elif choice == "4":
        contacts.clear()
        print("All contacts deleted successfully!")
    elif choice == "5":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")

# Q15
menu = {
    "Pizza": 200,
    "Burger": 100,
    "Pasta": 150,
    "Sandwich": 80,
    "Coffee": 50
}
order = {}
print("===== Restaurant Menu =====")
for dish, price in menu.items():
    print(dish, ":", "₹", price)
while True:
    dish = input("\nEnter dish name (or 'done' to finish): ")
    if dish.lower() == "done":
        break
    price = menu.get(dish)
    if price is None:
        print("Dish not available!")
        continue
    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Please enter a valid quantity!")
        continue
    order[dish] = order.get(dish, 0) + quantity
print("\n===== Restaurant Bill =====")
grand_total = 0
for dish, quantity in order.items():
    price = menu.get(dish)
    total = price * quantity
    print(dish, "x", quantity, "=", "₹", total)
    grand_total += total
print("---------------------------")
print("Grand Total: ₹", grand_total)
order.clear()
print("Order cleared successfully!")