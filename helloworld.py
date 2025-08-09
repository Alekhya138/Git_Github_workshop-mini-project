a = int(input("Enter number"))
b = int(input("Enter number"))
# Arithmetic Operators
print(a+b)
print(a-b)
print(a*b)
print(a%b)
print(a/b)
print(a//b)
print(a**b)
#logical operators
if(a % 2 ==0 and a % 3 !=0) :
    print("2 div but  not 3")
elif(b % 2 ==0 or b % 3==0):
    print("2 or 3 both are div")
else:
    print("Invalid")
#Relational operators
print(a==b)
print(a>=b)
print(a!=b)
print(a<=b)
#Bitwise operators
a = True
b = False
print(a & b)
print(a | b)
print(a^b)
print(a<<b)
print(a>>b)
#Membership
print(a is b)
print(a is not b)
nums =[5,9,3,7,2]
print(1 in nums)
print(5 not in nums)
#Conditional statements Eligibilty for job
if(a>=18 and a<=35 and b>=2) :
    print("Eligible for job")
else :
    print("Not Eligible")
#palindrome programme using control strcutures
n = int(input("Enter a number"))
rev = 0
ori = n
for i in range(n):
     digit = n %10
     rev = rev * 10 + digit
     n = n // 10
if(rev==ori) :
    print("Palindrome")
else :
    print("Not palindrome")
# Data Structures in Python
students={"name ": "alekhya" ,"Branch" : "CAi" , "Rollno" : 122} # dictionary
fruits =['apple' , 'banana', 'mango' , 'pomegranate'] #list
nums = (5, 8, 3 ,2) #tuple
allu = { 1,2,3,4,5} #set
print(students)
print(fruits)
print(nums)
print(allu)
#loop to dict
for student in students :
    print(f"{key} : {student[value]}")
#loop to print list
for fruit  in fruits :
    print(f"fruits :{fruits}")
for num in nums :
    print(f"nums :{nums}")
for i in allu :
    print("allu : {allu}")








