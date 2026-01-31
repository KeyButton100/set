A=set()
B={}
print (A, B)
C= {9,2,9,7,4,3,4}
D= {9,4,6,5,1,0,1}
C.add(8)
D.discard(2)
D.remove(4)
C.remove(3)
print (C, D)
#Union Operator
print (C.union(D))
print (C|D)
print (C.intersection(D))
print (C&D)
print (C.symmetric_difference(D))
print (C^D)

print (C.difference(D))
print (C-D)

print (D.difference(C))
print (D-C)