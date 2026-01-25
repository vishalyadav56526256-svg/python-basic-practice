students={
    "name":"vishal",
    "age":21,
    "course":"btech"
}
print(students)
print(type(students))
print(students["name"])
print(students.get("abd"))
students["age"]="45"
print(students)
students["village"]="kathiraon"
print(students)
print(students.keys())
print(students.values())
print(students.items())
students.pop("name")
print(students)
del students["course"]
print(students)
print(students.items())
print(students.items())
for key , val in students.items():
    print(key , val)






# 🟢 Basic Level (1–15)

# Dictionary kya hoti hai Python me?

'''
dictionary is the type of datatype in python.
it is muttable datatype .that can be modify the key value.
it store the data in key value in pairs .
   '''

# Dictionary aur list me kya difference hai?
'''
in list data store according to the indexing value .
and dictanory store the data in key value.

'''

# Dictionary ka syntax kya hota hai?
persons={
    "name":"ram",
    "age":32,
    "city":"varanasi"
}
print(persons)

# Key aur value kya hoti hai?

'''
key is unique identifier.
it is immutable.
through the key value we acces the value of the data.


value can be duplicate or muttable .


'''


# Kya dictionary me duplicate keys allowed hoti hain?
'''
not allow because it is unique and immutable.and the value of two data does not allow the same key.due to the wronge output.
'''

# Kya dictionary me duplicate values allowed hoti hain?
# /haa

# Dictionary me data ka order maintain hota hai ya nahi?
''' not maintain the data order because data store accoding to the key value
'''

# Empty dictionary kaise banate hain?
empty=dict()
print(empty)

space={
    
}
print(space)

# Dictionary me value access kaise karte hain?
men={
    "name":"rammu",
    "class":"btech"
}
print(men["name"])
print(men.get("class"))


# Agar key exist nahi karti ho to kya hota hai?
men={
    "name":"rammu",
    "class":"btech"
}
print(men["name"]) # direct acces me key not available "key error"
print(men.get("class")) # return none vaklue .


# get() method ka use kya hai?
men={
    "name":"rammu",
    "class":"btech"
}
print(men.get("course")) # output none dega

# Dictionary mutable hoti hai ya immutable?
# muttable hota hai
student = {"a": 1}
print(id(student))

student["b"] = 2
print(id(student))


# Dictionary me key kis type ki ho sakti hai?
'''
immutable hoti hai.
'''

# Kya list ko dictionary key bana sakte hain?
'''
nooo.
'''

# Dictionary ka real-life example batao
'''
it store the data 
'''

# 🟡 Intermediate Level (16–35)

# Dictionary me new key-value kaise add karte hain?
simple={
    "name":"hjdfg",
    "age":65
}

simple["newKey"]= "this is the new keyword"
print(simple)

# Existing value ko update kaise karte hain?
simple={
    "name":"hjdfg",
    "age":65
}

simple["age"]= "47"
print(simple)

# Dictionary se key-value delete kaise karte hain?
simple={
    "name":"hjdfg",
    "age":65
}
simple.pop("age")
print(simple)


# del aur pop() me difference kya hai?
simple={
    "name":"hjdfg",
    "age":65
}
delet_value = simple.pop("age")
print(simple)
print(delet_value)

del simple["name"]


# popitem() kya karta hai?
'''
popitem last se delete krta hai
'''
simple={
    "name":"hjdfg",
    "age":65
}
del_va =simple.popitem()
print(simple)
print(del_va)

# keys(), values(), items() kya return karte hain?
simple={
    "name":"hjdfg",
    "age":65
}
print(simple.items())

# Dictionary par loop kaise lagate hain?
simple={
    "name":"hjdfg",
    "age":65
}
for key,value in simple.items():
 print(key, ":", value)

# Sirf keys par loop kaise chalate hain?
humans={
    "men":"he",
    "women":"shial"
}
for key in humans.keys():
    print(key)

# Sirf values par loop kaise chalate hain?
humans={
    "human":"rajesh",
    "womens":"seela"
}
for value in humans.values():
    print(value)

# Dictionary copy kaise banate hain?
humans={
    "human":"rajesh",
    "womens":"seela"
}
students=humans.copy()
students["womens"]="deepa"
print(students)
print(humans)


# copy() aur = me difference kya hai?
humans={
    "human":"rajesh",
    "womens":"seela"
}
students=humans.copy()
new_dic = students


print(id(students))
print(id(new_dic))
'''
" copy()"
New dictionary create karta hai

Original dictionary safe rehti hai

Shallow copy hoti hai
'''
'''
"="
New dictionary nahi banata

Sirf reference copy karta hai

Dono variables same memory location ko point karte hain'''
a = {"name": "Vishal", "age": 22}
b = a

b["age"] = 30
print(a)
print(b)



# Do dictionaries ko merge kaise karte hain?
a={"name":"vishal","ab":"btech"}
b={"a":"23", "b":"43"}
c=a|b
print(c)

# update() method kya karta hai?
a={"name":"vishal","ab":"btech"}
b={"a":"23", "b":"43"}
a.update(b)
print(a)

# Dictionary comprehension kya hoti hai?

# Example do dictionary comprehension ka
animals={
    "name":"cow",
    "humans":"manish"
}
for x in range(10):
    animals[x]=x*x
    print(x)

# Dictionary length kaise nikalte hain?
length_count={
    "name":"raju",
    "course":"btech"
}
print(len(length_count))

# clear() method kya karta hai?
student = {
    "name": "Vishal",
    "age": 22,
    "city": "Delhi"
}

student.clear()
print(student)
###

student = {"a": 1, "b": 2}
print(id(student))

student.clear()
print(id(student))
'''
Same memory address
Sirf data clear hua, object delete nahi hua
'''

# Kya dictionary nested ho sakti hai?
'''
ha ho sakti hai
'''

# Nested dictionary ka example do
india={
    "country":"srilanka",
    "currency":"daka",
    "paisa":{
        "pakistan":"bhikhari",
        "bangladesh":"terrorist"
    }
}
print(india["paisa"]["pakistan"])
print(india["country"])

# 🔴 Advanced Level (36–50)

# Nested dictionary se value kaise access karte hain?
apple={
    "name":"python",
    "frameworks":{
        "django":"easy to learn",
        "flask":"lightweight"
    }
}

print(apple["frameworks"]["django"])


# Dictionary ke andar list kaise store hoti hai?
books={
    "name":"python",
    "authors":["author1", "author2"]
}
print(books["authors"][0])

# List ke andar dictionary ka example do
trees=[
    {"name":"vishal",
     "course":"btech"
     },
    {
    "name":"riya",
    "course":"btech"
    }
]
print(trees[1]["name"])

# JSON aur dictionary me kya relation hai?

# API response me dictionary ka use kaise hota hai?

# Dictionary ko list me convert kaise karte hain?
apple={
    "name":"python",
    "frameworks":{
        "django":"easy to learn",
        "flask":"lightweight"
    }
}
list_val=list(apple)
print(list_val)
list_val=list(apple.values())
print(list_val)

# List ko dictionary me convert kaise karte hain?=[]
name=[("name",54),("course","btech")]
dict_num=dict(name)
print(dict_num)
# Dictionary sorting kaise karte hain (key ke basis pe)?

# Dictionary sorting kaise karte hain (value ke basis pe)?

# fromkeys() method kya karta hai?

# Shallow copy aur deep copy kya hoti hai?
'''
Shallow copy me nested objects shared rehte hain, jabki deep copy me har level ka naya object create hota hai.
'''

# Dictionary memory efficient kyun hoti hai?
'''
Har key → hash value me convert hoti hai

Hash value ke basis par data store hota hai.

Dictionary hash table use karti hai aur sirf required key-value pairs store karti hai, isliye ye memory efficient hoti hai.
'''

# Dictionary search fast kyun hota hai?
'''
Dictionary hash table use karti hai aur sirf required key-value pairs store karti hai, isliye ye memory efficient hoti hai.
'''

# Dictionary use kab karni chahiye aur kab nahi?
'''
Use dictionary jab:

Key-value relation ho
username → password

Fast search chahiye
roll number se student data

Structured data store karna ho
API / JSON response

Unique identifier chahiye
ID based records
'''
