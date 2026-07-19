mystring="Hello, World!"
print(mystring)
mystring="Python is awesome   "
print(mystring)
#mystring[0]="J" #strings are immutable, this will raise an error
#reverse string
print(mystring[::-1])
string2='tom'
new=mystring+" "+string2
print(new)
if "z" in mystring:
    print("Yes, 'z' is present.")
mystring=mystring.replace("o","0")
print(mystring)
print(len(mystring))
mystring=mystring.strip()
print(mystring)
print(len(mystring))
print(mystring.find("is"))
print(mystring.count("o"))
print(mystring.count("0"))
mylist=mystring.split(" ")
print(mylist)
newstring=",".join(mylist)
print(newstring)