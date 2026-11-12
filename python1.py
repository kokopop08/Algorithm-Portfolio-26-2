



"""tup = ([3,4,5], 'myname')
tup[0][0] = 300
#tup[1][0] = 'M'
print(tup)
"""
"""
a = "My name is kim hyunjin"
asplit=a.split("|")
print(asplit)

b='123adv\t2354\t564\t23'
bsplit=b.split("\t")
print(bsplit)
"""
"""
a=["hello", "my", "name", "is", "kim", "hyunjin"]
ajoin=" ".join(a)
print(ajoin)
"""
#from abc import add
#add(10,20)

"""
if __name__ == "__main__":
    print("This is main function")

from math import *

from numpy import add
print(add(10,20))
"""
"""
voc = {'a':'ㅁ','b':'ㅠ'}
print(voc['a'])"""

"""
x=10
def foo():
    
    x=20
    print(x)

foo()
print(x)
"""
"""

import copy

o=[1,[2,3],4]
p=copy.copy(o)
q=copy.deepcopy(o)
o[1][0] = 200
print(o)
print(p)
print(q)
"""
"""
mylist = [['abcdf',3], ['xyz', 3], ['pqrasfasda', 4]]
sortlist = sorted(mylist, key=lambda x:(x[1], x[0]))
print(sortlist)
#print(mylist)
#mylist.sort()
#print(mylist)
"""

"""
class MyClass:
    def __init__(self, name):
        self.name = name
    a=10


print(MyClass.a)
MyClass.a=20
print(MyClass.a)

ob = MyClass("kim")
ob.a=500
print(MyClass.a, ob.a)
"""
"""
class Point:

    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
    def __str__(self):
        return "({0},{1})".format(self.x,self.y)
    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Point(x, y)
p1 = Point(2, 3)
p2 = Point(-1, 2)
print(p1 + p2) # p1.__add__(p2)
"""

"""
class Test:
    def __init__(self, value=0):
        self.value = value
    def __call__(self, x):
        self.value += x
        return self.value


class child(Test):
    def __init__(self, value=0):
        super().__init__(value)
    def __call__(self, x):
        self.value += x * 2
        return self.value
abc=child(10)
print(abc(10))
T1 = Test(5)
print(T1(10))
print(T1(100))
T2 = Test()
print(T2(10))
print(T2(100))
"""

"""
import re
m = re.search(r'[0-9]+', "This is Test #345")
if m:
    print(m.group())
    print(m.start(), m.end())
    print(m.span())

"""
"""
l = ["1", "2", "9", "0", "-1", "-2"]

# (1) 문자열을 정수 크기 기준으로 정렬
res1 = sorted(l, key=lambda x: int(x))
print(res1)
# 출력: ['-2', '-1', '0', '1', '2', '9']

# (2) 양의 짝수만 필터링 (0보다 크고 2의 배수인 수)
res2 = list(filter(lambda x: int(x) > 0 and int(x) % 2 == 0, l))
print(res2)
# 출력: ['2']

# (3) int로 변환해 10을 더한 뒤 다시 문자열(str)로 변환
res3 = list(map(lambda x: str(int(x) + 10), l))
print(res3)
# 출력: ['11', '12', '19', '10', '9', '8']


"""
"""
x='||'.join('A B C')
print(x)

a=['hello', 'world', 'python']
b=" ".join(a)
print(b)
"""

numbers = [4, 2, 7, 1]
print(numbers.sort())

