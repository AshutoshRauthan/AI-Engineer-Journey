from itertools import product
a = [1, 2]
b = ['a', 'b']
result = list(product(a, b))
print(result)

from itertools import permutations
c = [1, 2, 3]
result = list(permutations(c,2))
print(result)

from itertools import combinations, combinations_with_replacement
d = [1, 2, 5, 4]
result = list(combinations(d,2))
print(result)
comb_result = list(combinations_with_replacement(d,2))
print(comb_result)

from itertools import accumulate
import operator
result = list(accumulate(d,max))
print(result)

from itertools import groupby
e = [1, 1, 2, 3, 3,5, 4, 4, 4]
result = groupby(e,key=lambda x:x)
for key, value in result:
    print(key, list(value))

person = [{'name':'Tim', 'age':25}, {'name':'Dan', 'age':25}, {'name':'Lisa', 'age':30}]
result = groupby(person, key=lambda x:x['age'])
for key, value in result:
    print(key, list(value))
from itertools import count, cycle, repeat
for i in count(10):
    if i > 15:
        break
    else:
        print(i)

for i in cycle('AB'):
    print(i)
    break
for i in repeat('AB', 3):
    print(i)
