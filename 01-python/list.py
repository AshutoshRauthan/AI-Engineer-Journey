#lists :ordered,mutable,allow duplicate values
mylist =["banana", "apple", "orange", "grape"]
print(mylist)
item=mylist.pop()
print(item)
#methods
#. reverse,sort , remove ,clear, copy  are some of the methods used in list
mylist=[0]*5
print(mylist)
#list comprehension
mylist=[i+i for i in mylist]
print(mylist)