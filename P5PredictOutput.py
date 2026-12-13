a = 10
b = 10
print(id(a)) #140737430136368
print(id(b)) #140737430136368

print(id(a) == id(b))

#Output is True because a and b both are of type int and int is immutable object.Python reuses immutable object and as both variable points to same object so there memory address is same so if we compare both mem add they are same