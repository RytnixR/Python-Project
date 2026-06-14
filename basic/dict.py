dict1 ={} # it is a key value pair
b = set() #this is how to make empty set

print(b,type(b))
print(dict1,type(dict1))

dict = {"good":"something pleasant", "fetch": "to bring", "1":"the number 1"}

marks = {"Ramu": 65, "raka": 45,"harshit": 66,"shivani": 56,"naina": 88,"sankalp": 89}

print(dict["good"])
print(marks["naina"])

#dictionary is mutable
marks["Rytnix"] = 98

print(marks)

#marks.get will use to escape the error
print(marks.items())
print(marks.values())
print(marks.keys())