Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a="VIJAYAWADA"
A[0]
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    A[0]
NameError: name 'A' is not defined. Did you mean: 'a'?
a[0]
'V'
a[7]
'A'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'VIJAYA'
>>> a[8]
'D'
>>> b="I love vijayawada"
>>> a[8]
'D'
>>> b[9]
'j'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'VIJAYA'
>>> b[0]+b[1]+b[2]+b[3]+a[4]+a[5]
'I loYA'
>>> c="VIJAYWADA IS A ROYAL CITY"
>>> C="VIJAYAWADA IS A ROYAL CITY"
>>> C[16]+C[17]+C[18]+C[19]+C[20]
'ROYAL'
>>> C[22]+C[23]+C[24]+C[25]
'CITY'
>>> C[0]+C[1]+C[2]+C[3]+C[4]+C[5]+C[6]+C[7]+C[8]
'VIJAYAWAD'
>>> D="VIZAG IS A CITY OF DESTINY"
>>> D[0]+D[1]+D[2]+D[3]+D[4]
'VIZAG'
>>> D[11]+D[12]+D[13]+D[14]
'CITY'
>>> D[19]+D[20]+D[21]+D[22]+D[23]+D[24]+D[25]
'DESTINY'
>>> C[0]+C[1]+C[2]+C[3]+C[4]+C[5]+C[6]+C[7]+C[8]+C[9]
'VIJAYAWADA'
>>> #NEGATIVE INDEXING
>>> A="CODEGNAN IT SOLUTIONS"
>>> A[-12]+A[-11]
'IT'
>>> A[-20]+A[-19]+A[-18]+A[-17]+A[-16]+A[-15]+A[-14]
'ODEGNAN'
>>> +A[-21]+A[-20]+A[-19]+A[-18]+A[-17]+A[-16]+A[-15]+A[-14]
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    +A[-21]+A[-20]+A[-19]+A[-18]+A[-17]+A[-16]+A[-15]+A[-14]
TypeError: bad operand type for unary +: 'str'
>>> A[-21]+A[-20]+A[-19]+A[-18]+A[-17]+A[-16]+A[-15]+A[-14]
'CODEGNAN'
>>> B="I LOVE PYTHON"
>>> A[-1]+A[-2]+A[-3]+A[-4]+A[-5]+A[-6]
'SNOITU'
>>> A[-6]+A[-5]+A[-4]+A[-3]+A[-2]+A[-1]
'UTIONS'
>>> B[-6]+B[-5]+B[-4]+B[-3]+B[-2]+B[-1]
'PYTHON'
>>> B[-11]+B[-10]+B[-9]+B[-8]
'LOVE'
