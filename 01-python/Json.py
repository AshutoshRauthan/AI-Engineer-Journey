import json
person =  {"name":"ashu","age":21,"city":"DDN","country":"India" , "skills":["python","c","c++"], "vegetarian":True}
personJSON=json.dumps(person,sort_keys=True, indent=4)
print(personJSON)

with open('person.json','w') as file:
    json.dump(person,file,sort_keys=True, indent=4)

p=json.loads(personJSON)
print(p)

with open('person.json','r') as file:
    p=json.load(file)
    print(p)

class user:
    def __init__(self,name,age):
        self.name=name
        self.age=age
# user =user("ashu",21)
# userJSON=json.dumps(user.__dict__,sort_keys=True, indent=4)
# print(userJSON)

from json import JSONEncoder
class UserEncoder(JSONEncoder):
    def default(self, o):
        if isinstance(o, user):
            return {"name":o.name,"age":o.age,o.__class__.__name__:True}
        return JSONEncoder.default(self,o)
User =user("ashu",21)
userJSON=UserEncoder().encode(User)
print(userJSON)
 
