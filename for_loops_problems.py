# Basic repetition
# print numbers 1 to 10
"""
Start = 1
End = 10
Repeat = every number

"""
# for numbers in range(1,11):
#     print(numbers)


#2) print numbers 10 to 1 
"""
Start → 10
Stop → before 0
Step → -1

"""
# for number in range(10,0,-1):
#     print(number)


#3) user input : print numbers 1 to N

# N=int(input("enter the number :"))
# for numbers in range(1,N+1):
#     print(numbers)


# level-2 loops + conditions

# syntax
"""
for item in items:
    if condition:
        # action

        """
#1)print even numbers 1 to 20 or upto N

# number=int(input("enter a number:"))
# for each_number in range(1,number+1):
#     if each_number%2==0:
#         print(each_number)



#2) print number divisible 5

# n=int(input("enter a number:"))
# for number in range(1,n+1):
#     if number%5==0:
#         print("this is the number divisible 5 ",number)


# level 3 Number Logic

#1) sum of numbers

# sum=0
# for number in range(1,20):
#     sum=sum+number
#     print(sum)


# user input program


# total=0
# n=int(input("enter a number:"))
# for number in range(1,n+1):
#     total=total+number
#     print(total)


#2) multiplication table

# N=int(input("enter a number:"))
# for number in range(1,11):
#     i=N*number
#     print(N,"x",number,"=",i)


# user input sum of even numbers
# n=int(input("enter the number:"))
# sum=0
# for i in range(1,n+1):
#     if i%2==0:
#         print(i)
#         sum=sum+i
# print("the sum of even numbers:",sum)


# level 4 - accumalting or counting

#syntax for counting
"""
count = 0

for item in items:
    if condition:
        count += 1

"""
# syntax for adding
"""
total = 0

for item in items:
    total += item

"""
# count even numbers
# n=list(map(int,input("enter the numbers:").split()))
# count=0
# for item in n:
#     if item % 2==0:
#         print(item)
#         count+=1
# print("the total even nubers are:",count)



#2) count numbers greater than 50
# n=list(map(int,input("enter the numbers :").split()))
# count=0
# for item in n:
#     if item > 50:
#         print(item,end=" ")
#         count+=1
# print("\nthe total numbers greater than 50 is:",count)



#3) count positive numbers

# n=list(map(int,input("enter the numbers:").split()))
# count=0
# for item in n:
#     if item>0:
#         print("positive numbers:",item)
#         count+=1
# print("the total positive numbers are:",count)


# string logic

#1) print every character in a string
# name=input("enter your name:")
# count=0
# for char in name:
#     print(char)
#     count+=1
# print("the total characters in a word which you entered:",count)


#2)count vowels

# n=input("enter a word:")
# count=0
# for word in n:
#     print(word)
#     if word.lower() in "aeiou":
#         count+=1
# print("the vowels in a given word:"count)


#3) count a specific character
# n=input("enter a word:")
# char=input("enter a character u wanted to search:")

# count=0

# for item in n:
#     if item==char:
#         print(item)
#         count+=1
# print("the character u searched is appeared for",count,"times in a word")



# level 6 - List Logic

#1) print products

# products=list(input("enter the products:").split())
# for product in products:
#     print(product)



#2) find total of list

# products=list(input("enter the products:").split())
# total=0
# for product in products:
#     print(product)
#     total += 1
# print("the total products:-",total)

#3) find the largest number
# numbers=list(map(int,input("enter the numbers:").split()))
# largest=numbers[0]
# for number in numbers:
#     if number>largest:
#         largest=number
#         # print(number,end=" ")
# print("the largest number in the list is:",largest)



# nested loops
# we put one loop inside another loop

"""
for outer:
    
    for inner:
        ...


Outer loop = rows/main items

Inner loop = work inside each row
        
"""


#1) print 3X3 numbers 



# for row in range(1,4):
#     for column in range(1,4):
#         print(row,column)
"""
        Column
         1   2   3
       +---+---+---+
Row 1 |   |   |   |
       +---+---+---+
Row 2 |   |   |   |
       +---+---+---+
Row 3 |   |   |   |
       +---+---+---+


       The outer loop says:

"Give me a row."

The inner loop says:

"For that row, give me all the columns."


ROW 1
 ├── Column 1
 ├── Column 2
 └── Column 3

ROW 2
 ├── Column 1
 ├── Column 2
 └── Column 3

ROW 3
 ├── Column 1
 ├── Column 2
 └── Column 3

"""

# in user input

# rows=int(input("enter how many rows you want:"))
# columns=int(input("enter how many columns you want:"))
# sec_column=int(input("enter a number:"))

# for row in range(1,rows+1):
#     for column in range(1,columns+1):
#         for second_column in range(1,sec_column+1):

#             print(row,column,second_column)



#2) 1 X 3 multiplication table


# tables=int(input("enter upto how many tables you want:"))

# for table in range(1,tables+1):
#     for table_number in range(1,11):
#         print(table,"X",table_number,"=",table*table_number)



#3) compares two list

# employees=list(input("enter the employee names:").split())
# departments=list(input("enter the department  names:").split())

# for employee in employees:
#     for department in departments:

#         print(employee,"-",department)

"""
This produces every employee-department combination.

This type of logic becomes useful when comparing or matching data.

"""




# level -8 patterns problems


#1) print square
# for row in range(1,9):

#     for columns in range(1,11):
#         print("*",end=" ")
        
#     print()  # this print helps us to move for next line 


# user input


# row=int(input("enter the row number: "))
# column=int(input("enter the column number: "))

# for each_row in range(1,row+1):

#     for each_column in range(1,column+1):
#         print("#",end="  ")

#     print()#this print helps us to move for next line after inner loop (because of end) otherwise it will continue




#2) increasing triangle

# for row in range(1,6):
#     for column in range(1,row):
#         print(column,end=" ")
#     print()


# # 

# for rows in range(1,10):
#     for columns in range(0,rows):
#         print("*",end=" ")
#     print()



# # user input

# n=int(input("enter a number:"))

# for rows1 in range(1,n+1):
#     for columns1 in range(1,rows1):
#         print("$",end=" ")
#     print()



# #4) same number triangle

# for row in range(1,6):
#     for column in range(0,row):
#         print(row,end=" ")
#     print()


#5) decreasing triangle

# for row in range(6,0,-1):
#     for column in range(row):
#         print(column,end=" ")
#     print()

# # user input
# n=int(input("enter a number:"))
# for row in range(n+1,0,-1):
#     for column in range(row):
#         print(column,end=" ")
#     print()


# level 9 real world company problems

# employee total salary

# salaries=list(map(int,input("enter the employee salaries:").split()))

# total=0
# for salary in salaries:
#     print(salary)
#     total+=salary
# print("the total salary of employees:",total)


#2) inventory low stock

# products=input("enter the products:").split()
# stock=list(map(int,input("enter the stock:").split()))
# for i in range(len(products)):
#     if stock[i]<10:
#         print(products[i],"is low in stock.with stock of =",i)

# print("\nthe total products=",i,products)



#3)customer order total

prices = list(map(float, input("Enter product prices: ").split()))

total = 0

for price in prices:
    total += price

print("Total order amount =", total)