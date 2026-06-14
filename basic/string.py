name = "Rytnix"

print(name)

print(name[0:3]) #start from 0 and go all the way to 2 mean (n-1) = (3-1) here

print(name.capitalize())
print(name.upper())

print(name.count("r"))
print(name.isalnum())
print(name.isnumeric())


# input from user

name = input("Enter your name: ")

print(name)
print(type(name))

num = input("Enter a number: ")
print(num)
print(type(num))

print(int(num) + 2) # if we write print(num + 2) this will give error bcoz num is string and 2 is numeric value

a1 = "Rytnix"
a2 = 'Rytnix'
a3 = '''Rytnix'''

print(a1,a2,a3)