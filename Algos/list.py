lst = [n for n in range(5,30,5)]

print("The List elements: ", end= ' ')
for i in lst:
    print(i, end=' ')


print()
lst.append(30)

print(f"Popped item: {lst.pop(1)}")

print(f"Length of the list: {len(lst)}")

print(f"first item in the list: {lst[0]}")

print(f"last item in the list: {lst[len(lst)-1]}")
