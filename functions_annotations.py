def function(name : str, age: int = 23) -> str:
    print("This is an example for parameter annotations, please note that there is no actual " \
    "validations at runtime to ensure call values & return types are matching annotation types or not")
    print(f"values passed for name:{name} and age:{age}")
    return 'Returning a String'


function('sagar',)
print(function.__annotations__)