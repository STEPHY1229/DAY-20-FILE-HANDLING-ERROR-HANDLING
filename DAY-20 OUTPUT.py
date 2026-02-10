Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
enter:q
Traceback (most recent call last):
  File "C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py", line 25, in <module>
    a.write()
AttributeError: 'str' object has no attribute 'write'

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
Enter the Data:Manju Latha

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
data:Manju

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
data:I am Learning Python, Full-Stack course at codegnan vja. I want to Enhance my Skills.

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
data:I am Learning Python, Full-Stack course at codegnan vja. I want to Enhance my Skills.

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
I am Learning Python,
Full-Stack course at codegnan vja.
I want to Enhance my Skills.

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
I am Learning Python,


======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
I am Lear

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
['I am Learning Python,\n', 'Full-Stack course at codegnan vja.\n', 'I want to Enhance my Skills.']

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
['I am Learning Python,\n', 'Full-Stack course at codegnan vja.\n', 'I want to Enhance my Skills.']

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
I am Learning Python,
Full-Stack course at codegnan vja.
I want to Enhance my Skills.


[]

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
I 

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
Traceback (most recent call last):
  File "C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py", line 48, in <module>
    a=open("Python.txt")
FileNotFoundError: [Errno 2] No such file or directory: 'Python.txt'

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
Traceback (most recent call last):
  File "C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py", line 48, in <module>
    a=open("Python.txt")
FileNotFoundError: [Errno 2] No such file or directory: 'Python.txt'

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================

======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print(2+3)
5


======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #ARITHEMATIC OPERATORS
>>> a=5
>>> b=4
>>> print(a+b) #addition
9
>>> print(a-b) #subtraction
1
>>> print(a*b) #multiplication
20
>>> print(a//b) #integer division
1
>>> print(a/b) #float division
1.25
>>> print(a%b) #modulus
1
>>> print(a**b) #exponential (power)
625
>>> 
>>> # ASSIGNMENT OPERATORS
>>> a=3
>>> b=5
>>> print(a+=b)
SyntaxError: invalid syntax
>>> a+=b
>>> a
8
>>> b
5
>>> a-=b
>>> a
3
>>> a*=b
>>> a
15
>>> a//=b
>>> a
3
>>> a/=b
>>> a
0.6
>>> a%=b
>>> a
0.6
>>> a**=b
>>> a
0.07775999999999998
b
5
b+=a
b
5.07776

# COMPARISION OPERATORS
a=4
b=8
a<b
True
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
b=4
a==b
True

# LOGICAL OPERATORS
a=3
b=9
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b<a
True
a<=b or b>=a
True
a!=b or b==a
True
not True
False
not False
True

# IDENTIFY OPERATORS
a=8
if type(a) is int:
    print("TRUE ==> IT IS INT")

    
TRUE ==> IT IS INT
# DOUBLE ENTER THEN OUTPUT PRINTS
if type(a) is not int:
    print("FALSE")

    

# MEMBERSHIP OPERATORS (CHECKING)
a=0,1,2,3,4,5,6,7,8,9,10
if 8 in a:
    print("TRUE")
    print(8)

    
TRUE
8
if 20 not in a:
    print("NOT THERE")

    
NOT THERE
a="python",30,"java",2.78,"Hani"
if "Hani" in a:
    print("TRUE")
    print("Hani")

    
TRUE
Hani

>>> 
======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================

0
1
2
3
4
5
6
7
8
9
>>> 
======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
0 s1 s2 s3 s4 s5 s6 s7 s8 s9 s
>>> 
======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
0 1 2 3 4 5 6 7 8 9 
>>> 
======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
a:
...     0 1 2 3 4 5 6 7 8 90
Traceback (most recent call last):
  File "C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py", line 96, in <module>
    a=int(input("a:"))
ValueError: invalid literal for int() with base 10: ''
>>> 
======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
a:40
b:0
Traceback (most recent call last):
  File "C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py", line 98, in <module>
    print(a//b)
ZeroDivisionError: division by zero
>>> 
======================================================== RESTART: C:/Users/STEPHY HALLEL/Desktop/PYTHON/DAY-20 FILE HANDLING.py ========================================================
-10
