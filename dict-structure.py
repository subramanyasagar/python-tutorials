

userStatusDict = { 'Sagar':'Active','ABC': ['Inactive']}

print("Dict Keys are :" + str(userStatusDict.keys()))
print("Dict Values are :" + str(userStatusDict.values()))


for user,status in userStatusDict.copy().items():
	print(type(status))
	if isinstance(status,str) and status.lower() == 'inactive':
		del userStatusDict[user]
	if isinstance(status,list) and status[0].lower() == 'inactive':
		del userStatusDict[user]  


print('After removing inactive users:')
print(userStatusDict)

userStatusDict[1] = 39

print('get all keys and values using items()')

for k,v in userStatusDict.items():
	print(f"Key is :{k} and value is :{v}")

