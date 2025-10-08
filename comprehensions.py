def generate_square_list(max):
    lst = []
    for i in range(max+1):
        lst.append(i**2)

    return lst    


lst =  generate_square_list(10)

print(f"Above way of generating a square numbers list: {lst}")

print("\nAnother way of doing it using the comprehension lst = [x**2 for x in range(10)]")

y = 10
lst = [x**2 for x in range(y)]

print(f"Yields the same result: {lst}")


print("\nUsing comprehension to capitalize first character of each item in the list")

lst = [x.capitalize() for x in ['apple','bannana','kiwi']]

print(lst)


vec = [[1,2,3],[4,5,6],[7,8,9]]
for elem in vec:
    for num in elem:
        print(num)

lst = ['Sagar',1,1.0,False]

print(type(lst))
for i in lst:
    print(i, type(i))