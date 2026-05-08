Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#SLICING
#POSITIVE AND NEGTIVE SLICING
A="CODEGNAN"
A[0]+A[1]+A[2]+A[3]
'CODE'
>>> #SLICING
>>> A[0:3]
'COD'
>>> A[0:4]
'CODE'
>>> A[4:8]
'GNAN'
>>> A[:4]
'CODE'
>>> A[4:]
'GNAN'
>>> A="WORK UNTIL YOU SUCCED"
>>> A[0:4]
'WORK'
>>> A[5:10]
'UNTIL'
>>> A[11:14]
'YOU'
>>> A[15:]
'SUCCED'
>>> B="SIMPLE IS BETTER THAN COMPLEX"
>>> A[0:6]
'WORK U'
>>> B[0:6]
'SIMPLE'
>>> B[10:16]
'BETTER'
>>> B[17:21]
'THAN'
>>> B[22:]
'COMPLEX'
>>> A="KILL THEM WITH YOUR SUCCESS"
>>> A[-7:0]
''
>>> A[-7:]
'SUCCESS'
>>> A[-12:-8]
'YOUR'
>>> A[-17:-13]
'WITH'
>>> A[-22:-18]
'THEM'
>>> A[-27:-23]
'KILL'
>>> B="ALL IS WELL"
>>> B[-4:]
'WELL'
>>> B[-7:-5]
'IS'
>>> B[-11:-8]
'ALL'
