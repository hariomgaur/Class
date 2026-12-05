# excersise for operator.

#Find the sum of 10 and 20.
number1 = 10
number2 = 20
sum = number1 + number2
print("The sum of Num1 and Num2 is:",sum)

#Find the difference between 50 and 18.

alpha = 50
beta = 18
sub = alpha - beta
print("The difference between Alpha and beta is:",sub)

#Find the product of 9 and 7.

Val1 = 9
Val2 = 7
product = Val1 * Val2
print("product of 9 and 7 is:",product)

#Find the remainder when 5000 is divided by 2.

red = 5000
white = 2
rem = 5000 % 2
print("Reminder of 5000 % 2:",rem)

#Find the square of 12 using the power operator.

num1 = 12
num2 = 2
power = num1 ** num2

print("Square of 12 using power operator:",power)

#Find the cube of 5 using the power operator.

one = 5
two = 3
cube = one ** two
print("The cube of 5 is:",cube)

#Find the floor division result when 29 is divided by 5.

value1 = 29
value2 = 5
floor = value1 / value2
print("The floor devision of 29 by 5 is:",floor)

# .                              2. Comparison (Relational) Operators

#Check whether 10 is greater than 5.

var1 = 10
var2 = 5
great = var1 > var2
print("Yes, 10 is greater then 5: ",great)

#Check whether 15 is less than 25.

numb1 = 15
numb2 = 25
checkless = numb1 < numb2
print("Yes! 15 is less then 25: ",checkless)

#Check whether 20 is equal to 20.

cla = 20
bla = 20
checking = cla == bla
print("checking both 20 and 20 equal each other:", checking)

#Check whether 30 is not equal to 10.

ops = 30
voops = 10
voda = ops != voops
print("Yes, 30 is not equal to  10",voda)

#Check whether 45 is greater than or equal to 40.

nomber1 = 45
nomber2 = 40
res = nomber1 > nomber2 or nomber1 == nomber2
print("Yes, 45 is greater then 40 but not equal to 40: ",res)

#Check whether 8 is less than or equal to 3.

nmbr1 = 8
nmbr2 = 3
check = nmbr1 < nmbr2 or nmbr1 == nmbr2
print("no 8 is not less then 3 or not equal to 3 as well. ",check)

#Check the result of True and False.  (both should be true for printing ture)
var3 = 10
var4 = 20
sar = var3 > var4 and var3 > var4
print("checking condition of var3 and var4 using AND operator: ",sar)

#Check the result of True or False. (any one condition should be ture)
digit = 40
visit = 60
candi =  digit > visit or visit > digit
print("checking condition using OR operator: ",candi)

#Check the result of not True. probelmatic need to check
# value10 = 5000
# value20 = 100
# cindi = value10 not value20
# print(cindi)

# Check the result of not False.

#_________________________________________________________________________________________________________________

#Start with x = 10 and increase its value by 5.
x = 10
x += 5
print("Now current value of x is:",x)

#Start with x = 20 and decrease its value by 4.
x = 20
x -=4
print("Now the current value of x is: ",x)

#Start with x = 6 and multiply it by 3.
x = 6
x *= 3
print("New x value is: ",x)

#Start with x = 40 and divide it by 2.
x = 40
x /= 2
print("now x is:",x)

#Start with x = 5 and raise it to the power 2.
x = 5
x **= 2
print("now new value of x is: ",x)

#Start with x = 20 and divide by 3 to find the remainder.

x = 20
x /= 3
print("Now x is has only reminder:",x)

#Check whether a = 10 and b = 10 are the same object using is.
A = 10
B = 10
print("A's ID is:",id(A))
print("B's ID is: ",id(B))

#Check whether a = [1, 2, 3] and b = [1, 2, 3] are the same object using is.
a = [1,2,3]
b = [1,2,3]
print("The ID of A/location: ",id(a))
print("The ID of B/location:",id(b))

#Check whether a and b are not the same object using is not.
abc = 20
xyz = 20
print("abc object",id(abc))
print("xyz object",id(xyz))

#Check whether the letter "a" is present in the string "apple".
variab = "apple"
ss = "a" in variab
print("Yes A is in apple",ss)

#Check whether the letter X is not present in the string "Python";.
vari = "python"
osi = "x" is not vari
print("X is not present in",osi)

#Check whether the number 3 is present in the list [1, 2, 3, 4, 5].
LIST = [1,2,3,4,5]
ch = 3 in LIST
print("Yes, 3 is in: ",ch)

#Use Walrus operator
#Walrus operator is used for instant assigning a variable with their value.
print("new variable is assigned ",Ana := 25)
