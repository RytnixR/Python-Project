print("hello world")

# Comments in Python

#for single line

''' this for
multiline'''

# Variables in Python
a = 3
print(a)
b=4
print(b)
a = 6.2
print(a)
c = True  # pr False --> these are boolean variables
print(c)

d = "Rytnix"  # if d = Rytnix this will show error "" this is must alse '' this will work
print(d)

e = None

# Typecasting in Python

f = "5"
print(f)
g = 5
print(g)

print(g == f) # because one is string and another is no.

print(int(f) + 1)  # print(f+1) will give error

# Operators in Python

num1 =10
num2 = 3

# Arithmetic operator

print("num1 + num2 is ",num1+num2)
print("num1 * num2 is ",num1*num2)
print("num1 / num2 is ",num1/num2)
print("num1 - num2 is ",num1-num2)
print("num1 // num2 is ",num1//num2) #questent without point no. mean give whole no. 10//3 = 3
print("num1 ** num2 is ",num1**num2) # 2**4 = 2^4 = 16
print("num1 % num2 is ",num1%num2) # give reminder

# Assignment operator

a = 4
a += 2 # same for -= ,*= , /= , //= , %= , **=

print(a)

# Comparison operator

x = 8
y = 2
z = 8

print(x>y)
print(x<y)
print(x!=y)
print(x==y)

# Logical operator

print(x==z and x<y)
print(x==z or x<y)
print(not(0)) # any no is consider True

# indentation
'''
def func1():
    #this space is indentation
    print(3)
'''

