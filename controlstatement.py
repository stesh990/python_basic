# Eligible to vote
age=int(input("Enter Age"))

if age>=18:
  print("You are eligible to vote ")
else:
  print("You are not viable to vote.Underage....")

#   script that checks if a number is odd or even

number=int(input("Enter Number"))

if number % 2 == 0:
     print("Even Number")
else:
     print("Odd Number")   

password=input("Enter password:")

if password == "pyton123":
      print("Correct password")
else:
      print("Wrong password") 


#  script that checks largest number beetween three numbers     


num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
num3=int(input("Enter the third number:"))

if num1>num2 and num1>num3:
    print(f"{num1} is the largest number")
elif num2>num1 and num2>num3:
    print(f"{num2} is the largest number")
elif num3>num1 and num3>num2:
    print(f"{num3} is the largest number")  
else:
    print("They are Equal")
              

    