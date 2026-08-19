import random

a=random.uniform(1,10)
print(a)
a=random.randint(1,10)
print(a)
a=random.random()
print(a)
a=random.choice([1,2,3,4,5])
print(a)
a=random.sample([1,2,3,4,5],3)
print(a)
a=[1,2,3,4,5]
random.shuffle(a)
print(a)
random.seed(4)
print(random.random())
print(random.randint(1,10))

import secrets
mylist = [1,2,3,4,5]
print(secrets.choice(mylist))

import numpy as np
a = np.random.randint(0,100000,(3,3))
print(a)
np.random.shuffle(a)
print(a)
np.random.seed(4)
print(np.random.rand(3,3))

