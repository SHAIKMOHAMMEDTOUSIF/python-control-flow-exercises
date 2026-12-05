# 1) print nmbrs 1 to 5

"""
while condition:
    # work to repeat
"""

# number=1
# while number <= 5:
#     print(number)
#     number=number+1

# # user input
# number=int(input("enter a number:"))
# while number <= 40:
#     print(number)
#     number=number+1


# #2) print numbers from 5 to 1

# number=5
# while number >= 1:
#     print(number)
#     number=number-1

# # user input

# number=int(input("enter a number:"))
# while number >= 1:
#     print(number)
#     number=number-1


# #3) print even numbers from 2 to N

# number=int(input("enter a number:"))
# end_number=int(input("enter a number:"))
# while number <= end_number:
#     print(number)
#     number=number+2


# # 4) find sum of numbers 1 to 5 or upto N
# number=int(input("enter a number:"))
# end_number=int(input("enter a number:"))
# sum=0
# while number <= end_number:
    
#     number=number+1
#     sum=sum+number
    
#     print(sum)


#5) print even numbers and find their sum

# numbers=int(input("enter a number:"))
# end_numbers=int(input("enter a number:"))

# sum=0

# while numbers <= end_numbers:
#     print(numbers)
#     sum=sum+numbers
#     numbers=numbers+2
    
# print("the sum of even numbers:",sum)



# #6) keep asking password until it is correct

# correct_username="shaik Tousif"
# correct_password="hero@21434"

# username=input("enter the username:")
# password=input("enter the password:")

# while username!=correct_username or password!=correct_password:
#     print("\ninvalid password or username")

#     username=input("\nenter username again:")
#     password=input("enter the password again:")

# print("\nLogin Sucessfull")
# print("Welcome...",username)


# 7) ask the user for number until they enter 0

# number=int(input("enter a number:"))
# while number != 0:
#     print("you entered number is ",number)
#     number=int(input("\nenter another number:"))
# print("\nok ...!.The number is matched and programme stopped.")



# #8) count digits in a number


# number=int(input("enter a number:"))
# count=0
# while number>0:
#     number = number//10
#     count+=1
# print(count)



#9) reverse a number

number=int(input("enter a number:"))
reverse=0
while number>0:
    digit=number % 10               # 1234 % 10 = 4     => 123 % 10=3
    reverse=reverse*10+digit        # 0 * 10 + 4 = 4    => 4*10+3=43
    number=number//10               # it removes the last digit for each iteration 1234//10 => 4 , 3 ,2, 1
print("reverse of number:",reverse)

