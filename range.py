number = int(input("Enter the high number: "))
print("Loop from number 0 to given number")
for i in range(number):
    print(i)

print("Loop only even numbers until the high number: ")
for i in range(0, number, 2):
    print(i)    


names = ['Sagar','Name']

#Iterating over a list at run time based on the len and range function
for i in range(len(names)):
    print(names[i])