from collections import deque

print('\n******List Sort Methods******\n')
lst = ['bananas','apples','dates','kiwi']

#Sort the list basic kind of sort based on the alphanumeric order
lst.sort()

print(f'Sort based on the alphabetical order:{lst}')


#Sort the same list in reverse order of alphanumeric

lst.sort(reverse=True)

print(f'Sorted by reverse alphabetical order:{lst}')

#Sort the list based on attribute of function of a list. In this case we are sorting based on the length of each item in the list instead
#of the alphanumeric order

lst.sort(key=len)

print(f'Sorted based on the length of each item in the list: {lst}')

#Print number of occurances of the list
print(f"Number of occurances of apple in the list: {lst.count('apples')}")

#Print number of occurances starting to search from specific index
print(f"Number of occurances of apple starting from a specific index: {lst.index('apples',1)}")


print('\n******List as Stack Methods******\n')
lst = ['1','2','3']

print(f'Initial List size:{lst}')

lst.append('0')
print(f'Item appended to the last of the lsit{lst}')

lst.pop()
print(f'pop without arguments removes the last item from the list:{lst}')


print('\n******List as Queue Methods******\n')
lst = ['1','2','3']

print(f'Initial List size:{lst}')

lst.insert(0,'0')
print(f'Item appended to the last of the lsit{lst}')

lst.pop(0)
print(f'pop with index as first argument removes the specific index item from the list:{lst}')

print("\n*******It is not adivasable to use a list for queueing since inserting elements at first or removing elements at first index will have to " \
"rearrange the queue entirely and will have o(n) complexity instead use a dequeue*******")

lst = deque(['1','2','3'])

lst.appendleft('0')

print(f'Add items using the appendleft() method: {lst}')

lst.popleft()

print(f'Remove items from the left of the queue:{lst}')

