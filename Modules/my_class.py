class MyClass:
    foo = 10

    def my_method():
        print("My Method is Local to a class")

print(MyClass.foo)
MyClass.foo = 30
MyClass.my_method()

print("Instantiate the class")
x = MyClass()
print(f"Before assignmement: {x.foo}")
x.foo = 40
print(x.foo)
print(MyClass.foo)
