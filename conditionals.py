# if condition
"""
the IF condtion statements executes the block code when the condition is TRUE

if condition:
    statement

"""
# age=int(input("enter your age:"))
# if(age>=18):
#     print("your eligible for vote...")


# if else 

"""
in if else statement condition there will be two possible conditions
here the (if condition ) gets true it execute the code or if it fails it goes to Else block
the else block will execute

"""
# balance=float(input("enter your balance:"))
# amount=float(input("enter your withdrawl amount:"))

# if balance>=amount:
#     print("you can withdraw the amount u need ")
# else:
#     print("u entered the withraw amount is less than ur balance")


# if ..elif..else
"""
if-elif-else is used when there are multiple possible conditions or outcomes.

 if condition is true it excute the block of code or goes to 
 elif condition then if it is true  it execute the block of code or goes to
 else this will execute the code


"""

# employee_name=input("enter the employee name:").title()
# rating=int(input("enter the rating for employee(1 - 5):"))

# if rating==5:
#     print(employee_name,"- Outstanding performance")
# elif rating==4:
#     print(employee_name,"- Excellent performance")
# elif rating==3:
#     print(employee_name,"- Good performance")
# elif rating==2:
#     print(employee_name,"- need to improve the perfomance ")
# else:
#     print(employee_name,"poor in performance")


"""
Loan Eligibility

A bank may check whether a person's salary meets a minimum requirement.
"""
# name=input("enter the customer name:").strip().title()
# salary=float(input("enter the custmer salary:"))

# if salary>30000:
#     print(name," is eligible for initial loan screening....")
# else:
#     print(name,"does not meet ur salary with loan requirment")



# AND
"""
and is used when all conditions must be True.

Job Application

Age must be 18 or above
Degree must be available
"""


# age = int(input("Enter your age: "))
# degree = input("Do you have a degree? (yes/no): ").strip().lower()

# if age>=18 and degree=="yes":
#     print("you are eligible with job applictaion")
# else:
#     print("you are not eligible for job..try next time.")



# or
"""
or is used when at least one condition must be True.

Customer Login
A website may allow a customer to identify themselves using either:

Email
Phone number

"""

# email=input("enter the customer email:").strip().lower()
# phone_nmbr=input("eneter the customer phone nmbr:")

# if email !="" or phone_nmbr !="":
#     print("customer information received")
# else:
#     print("the customer information is not received\n so please provide email or phone number")


# not
"""
not reverses a Boolean value.

"""
# logged_in = input("Are you logged in? (yes/no): ").strip().lower()

# if logged_in == "yes":
#     print("Welcome to your account")
# else:
#     print("Please login before continuing")



# logged_in = input("Are you logged in? (yes/no): ").strip().lower()

# is_logged_in = logged_in == "yes"

# if not is_logged_in:
#     print("Please login before continuing")
# else:
#     print("Welcome to your account")



# in operator
"""in checks whether a value exists inside a collection,
 such as a string, list, tuple, set, or dictionary."""


# departments = ["CSE", "ECE", "EEE", "MECH"]
# dept=input("enter your dept:").strip().upper()
# if dept in departments:
#     print("your department is available")
# else:
#     print("your dept is not available")


# not in
"""not in checks whether a value does not exist inside a collection."""

# departments = ["CSE", "ECE", "EEE", "MECH"]
# dept=input("enter your dept:").strip().upper()
# if dept not in departments:
#     print("your department is not available\n please select the dept from the above list")
# else:
#     print("your dept is  available")



#Conditions with Strings


# customer_name=input("enter your name:").strip().title()
# issue=input("enter your issue type:").strip().lower()

# if issue == "payment":
#     print(customer_name, "- Your request has been sent to the payment team")
# elif issue == "delivery":
#     print(customer_name, "- Your request has been sent to the delivery team")
# else:
#     print(customer_name, "- Your request has been sent to general support")


# Conditions with Lists

# products = ["Laptop", "Mobile", "Tablet", "Keyboard"]

# product = input("Enter product name: ").strip().title()

# if product in products:
#     print(product, "is available in our catalog")
# else:
#     print(product, "is not available in our catalog")


# conditions with tuple

# company_departments = ("HR", "IT", "Finance", "Sales")

# department = input("Enter department: ").strip().upper()

# if department in company_departments:
#     print(department, "is a company department")
# else:
#     print(department, "is not a valid department")


# conditons with set

# authorized_roles = {"admin", "manager", "employee"}

# role = input("Enter your role: ").strip().lower()

# if role in authorized_roles:
#     print("Access granted")
# else:
#     print("Access denied")



# conditions with dictionary


employees = {
    "E101": "Rahul",
    "E102": "Aisha",
    "E103": "John"
}

employee_id = input("Enter employee ID: ").strip().upper()

if employee_id in employees:
    print("Employee found")
    print("Employee name:", employees[employee_id])
else:
    print("Employee ID not found")