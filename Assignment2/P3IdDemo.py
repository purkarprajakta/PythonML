#what does id() returns?Is the value  returned by id same for 2 var holding same value
x=10
y=10
print(id(x))
print(id(y))

a = [10]
b = [10]
print(id(a))
print(id(b))
#id function returns unique identity-memory address of an object
#if the object is of immutable then it returns same memory address(value) for same variable data.
#if the object is of mutable then it return diffrent memory address i.e id returns diffrent value even if variable hold same value