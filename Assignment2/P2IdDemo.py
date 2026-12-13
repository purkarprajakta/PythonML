#Diffrence
a = 10
b = 10
print(type(a))
print(id(a)) #same memory address
print(type(b))
print(id(b)) #same memory address
#Both variables points to same object, python reuses immutable object,int is immutable

a = [10] 
b = [20]
print(type(a))
print(id(a))    #Diffrent memory address
print(type(b))
print(id(b))    #Diffrent memory address

# both variables uses diffrent memory address,List are immutable and seperate memory is allocated,list are mutable
#If the object is immutable python can use same memory address,if object is mutable diffrent mem add is allocated


