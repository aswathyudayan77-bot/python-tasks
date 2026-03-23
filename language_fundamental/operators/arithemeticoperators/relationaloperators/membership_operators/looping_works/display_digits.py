

"""
number = 543

last_digit = number%10 => 543%10=>3

number = 543//10 => 54

last_digit = number % 10 => 54%10 => 4

number = number//10 => 54//10=>5

"""

number = int(input("enter number")) #123

while(number!=0): #123!=0 12!=0 1!=0 0!=0

  last_digit = number%10 #123%10=>3 12%10=2 1%10=1

  print(last_digit) #3 2 1

  number=number//10#number = 123//10=>12 number = 12//10=1