mydict={"name": "Alice", 
        "age": 30, 
        "city": "New York"}
print(mydict)
newdict= dict(name="Bob", age=25, city="Los Angeles")
print(newdict)
#methods
print(len(mydict))
print(mydict["name"])
print(mydict.get("age"))
print(mydict.get("sec","not available"))
for k,v in mydict.items():
    print(k,v)
print(mydict.get(0))