l1 =[2,5,76,5,2,766,"Raka"]

print(type(l1))
print(l1)

#string is immutable but list are mutable
l1.remove("Raka")
print(l1)
l1.sort()
print(l1)
l1.pop()
print(l1)
l1.append(888)
print(l1)
l1.extend([6,7,34,99])
print(l1)
print(l1.index(2))

l1[0] = "Rytnix"
print(l1)