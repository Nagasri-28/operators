Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic operators
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a*b)
8
print(a//b)
0
print(a/b)
0.5
print(a%b)
2
pirnt(a**b)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    pirnt(a**b)
NameError: name 'pirnt' is not defined. Did you mean: 'print'?
print(a**b)
16
 #assignment
x=3
y=5
x+=y
x
8
x-=7
x
1
x*=6
x
6
x//=5
x
1
x/=3
x
0.3333333333333333
x**=9
x
5.0805263425290837e-05
x%=3
x
5.0805263425290837e-05
#comparision
a=5
b=10
a<b
True
b,a
(10, 5)
b<a
False
a=b
a==b
True
a!=b
False
a<=b
True
a>=b
True
b<=a
True
b>=
SyntaxError: invalid syntax
b>=a
True
#logical
x=8
y=12
x<y and y>x
True
x<=y and y>=x
True
x!=y and x==y
False
x<y or y>x
True
x>=y or x<=y
True
x!=y or x==y
True
#identify
a=10
if type(a) is int:
    print("it is true")
... 
...     
it is true
>>> if type(a) is not int:
...     print("true")
... 
...     
>>> 
>>> #membership
...     
>>> a=1,2,3,4,5,6,7,8,9,10
>>> if 10 in a:
...     print(10)
... 
...     
10
>>> if 20 in a
SyntaxError: expected ':'
>>> if 20 in a:
...     print(20)
... 
...     
>>> if 20 not in a:
...     print(20)
... 
...     
20
>>> #bitwise
#AND
>>> a=4
>>> b=6
>>> bin(4)
'0b100'
>>> bin(6)
'0b110'
>>> a&b
4
>>> a=7
>>> b=9
>>> bin(7)
'0b111'
>>> bin(9)
'0b1001'
>>> a&b
1
>>> a=1
>>> b=4
>>> bin(1)
'0b1'
>>> bin(4)
'0b100'
>>> a&b
0

