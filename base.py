import math
import cowsay
from operator import truediv

print("hello world")
a=4
b=5
c=a+b
print(c)

for i in range(5):
    print(i)

print("hello again")

a=7
#I'm a comment
for i in range(8):
    print(i)

print(i)

#S,P
s=0
p=1
for i in range(5):
    s=s+(i+1)
    p=p*(i+1)
print("Suma, Produs")
print(s)
print(p)

suma=(5*(5+1))/2
print(suma)

f=math.factorial(5)
print(f)

print(type(f))
print(type(suma))

var_b = False
print(type(var_b))

if var_b and True:
    print(var_b)

numar1_binar = 0b0000
numar2_binar = 0b1001

print(numar1_binar & numar2_binar)
print(numar1_binar | numar2_binar)
print(~numar1_binar)
print(numar2_binar >> 2)
print(numar2_binar << 2)

#variables

print(id(numar1_binar))


e=7

