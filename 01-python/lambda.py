#lambda arguments : expression
add10= lambda x:x+10
print(add10(5))

mul=lambda x,y:x*y
print(mul(2,3))

points2d = [(1,2),(15,1),(5,-1),(10,4)]
sort=sorted(points2d,key=lambda x:x[1])
print(sort)

# map(function, iterable(seq))
a=[1,2,3,4,5]
b=list(map(lambda x:x*2,a))
print(b)
c=[x*2 for x in b]
print(c)

# filter(function, iterable(seq))
a=[1,2,3,4,5]
b=list(filter(lambda x:x%2==0,a))
print(b)
c=[x for x in a if x%2==1]
print(c)

# reduce(function, iterable(seq))
from functools import reduce
a=[1,2,3,4]
prod=reduce(lambda x,y:x*y,a)
print(prod)