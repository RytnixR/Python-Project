print("for loop in range")
for i in range(5):
    print(i)

a = [3,54,1,55,2]
print("for loop in list,set,tuple, etc.")
for item in a:
    print(item)

#while loop

print("while loop")
i = 0
while(i<10):
    print (i)
    i += 1

while(True):
    num =int(input("Enter 0 to terminate while loop else it will stuck in infinite loop: "))
    print (num)
    if(num == 0):
        break # break end the loop while continue skip that ittration or code below it

print("Program has finished executing...")