# For loop
"""
A for loop is used in Python when we want to repeat the same task for every item in a collection or
 for a fixed number of times.

for loop means . it takes each item one by one and do the same work until all items are finished

# 
A for loop is especially useful when you have multiple items and want to perform the same operation on each item.
"""
# basic syntax

# for variable in collection:
#     statement


# While loop
"""
a while loop is used when we want to repeat a task long as when the condition is True

while loops means keep doing the work until the while codition get True


#In a while loop, make sure something changes inside the loop so the condition eventually becomes False;
 otherwise, you may create an infinite loop.
"""
# basic syntax

# while condition:
#     statement

password = ""

while password != "admin123":
    password = input("Enter password: ")

print("Login successful")



"""                   PYTHON LOOPS
                         │
             ┌───────────┴───────────┐
             │                       │
           FOR                    WHILE
             │                       │
     "For every item"       "While condition is True"
             │                       │
     ┌───────┴───────┐               │
     │               │               │
   List            range()       condition
   String                         │
   Tuple                          ↓
   Dictionary                  True → Repeat
                                  │
                               False
                                  ↓
                                 STOP 
                                 """