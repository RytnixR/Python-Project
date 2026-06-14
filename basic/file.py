s = "Rytnix is a execelent human being"

# writing to a file

# with open("test.txt", "w") as f:
#     f.write(s)

'''long way to write in a file but we need to close in it is given below
f = open("test.txt", "w")
f.write(s)
f.close()
'''

# Reading to a file

with open("test.txt", "r") as f:
    k = f.read()
    print(k)

# appending to a file

# with open("test.txt", "w") as f:
#     f.write("I am writing") # this will delete old data and replace it with new


with open("test.txt", "a") as f:
    f.write(" I am a unique one")