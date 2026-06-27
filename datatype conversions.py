Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatype conversions
#int()
int(9)
9
int(6.5)
6
int("likitha")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("likitha")
ValueError: invalid literal for int() with base 10: 'likitha'
int(6+9j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(6+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#float()
float(7)
7.0
float(5.9)
5.9
float("likitha")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("likitha")
ValueError: could not convert string to float: 'likitha'
float(6+9j)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(6+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
#string()
str(7)
'7'
>>> str(9.8)
'9.8'
>>> str("likitha")
'likitha'
>>> str(5+9j)
'(5+9j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> #complex()
>>> complex(5)
(5+0j)
>>> complex(7.8)
(7.8+0j)
>>> ccomplex("Likitha")
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    ccomplex("Likitha")
NameError: name 'ccomplex' is not defined. Did you mean: 'complex'?
>>> complex(6+7j)
(6+7j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> #bool()
>>> bool(6)
True
>>> bool(7.9)
True
>>> bool("Likitha")
True
>>> bool(6+7j)
True
>>> bool(True)
True
>>> bool(False)
False
