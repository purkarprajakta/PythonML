#why does input function return string always?how to convert it to another datatype?

a=input("Enter a input: ")
print(a)
print(type(a))

#input() returns string because Python treats everything entered through keyboard (which is standard input) as a text instead of guessing type.

#to convert one type to another python provide build in function using that we can do type casting
a="100"
b=int(a)
print(b)
print(type(b))

#other build in function for conversion-float().str(),bool(),list(),tuple(),set(),dict()
