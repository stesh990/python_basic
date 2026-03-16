# list datastructure
#ordered
#indexed
#changeable/mutable
names=["Janet","Alice","Stella","Jael","Beth"]
names.append("samuel")
names.insert(1,"Sylvia")
print(names)
names[0]="Peter"
print(f"My name is {names[0]}")



# tuples datasructure
# ordered
#indexed
# unchangeable/immutable
country=("Australia","Canada","Korean","Japan","British")
print(country)
print(f"I was born in {country[0]}")



# set datastructure
#unordered
#No index
cars={"Mazda","Nissan","Forester","Prado","BMW"}
print(cars)

# dictionary datastructure
#key value pair
#mutable
staff={"name":"Stella","Age":35,"Salary":"ksh 250,000"}
print(f"Employee name is {staff['name']}")
print(f"Employee age is {staff['Age']}")
