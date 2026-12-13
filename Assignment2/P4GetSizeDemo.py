#Purpose of getsizeof-getsizeof() returns memory size occupied by an object
#memory size is diffrent for diffrent datatypes because  diffrent type of data need diffrent amount of information to represent.Integer rerepsent whole number,float represent decimal as they store diffrent amount/size of data so there memory requirement is also diffrent

from sys import getsizeof
x=1000000
print(getsizeof(x)) #28

y=3.14111111
print(getsizeof(y)) #24

name="Prajakta"
print(getsizeof(name)) #49

a = [10,20,30]
print(getsizeof(a)) #88


