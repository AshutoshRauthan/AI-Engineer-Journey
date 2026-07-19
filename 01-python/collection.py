from collections import Counter
a="aaaaaaaaabbbbbaaaccccdad"
counter=Counter(a)
print(counter)
print(counter.items())
print(counter.keys())
print(counter.values())
print(counter.most_common(2))
from collections import namedtuple
Point=namedtuple("Point","x y")
p1=Point(1,2)
print(p1)
print(p1.x)
print(Point._fields)
from collections import OrderedDict
ordered_dict=OrderedDict()
ordered_dict["a"]=1
ordered_dict["b"]=2
ordered_dict["c"]=3
ordered_dict["z"]=4
print(ordered_dict)
from collections import defaultdict
default_dict=defaultdict(int)
default_dict["a"]=1
default_dict["b"]=2
print(default_dict["c"])
from collections import deque
mydeque=deque()
mydeque.append(1)
mydeque.append(2)
mydeque.append(3)
print(mydeque)
mydeque.appendleft(0)
print(mydeque)
mydeque.pop()
print(mydeque)
mydeque.popleft()
print(mydeque)
mydeque.extend([4,5,6])
print(mydeque)
mydeque.extendleft([-1,-2,-3])
print(mydeque)
mydeque.rotate(2)
print(mydeque)
