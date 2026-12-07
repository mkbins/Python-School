data_person = {
    "name": "John",
    "last_name": "Doe",
    "age": 21,
    "langs": ["Python", "Javascript", "HTML", "CSS"],
}

print(list(data_person.keys()))
print(list(data_person.values()))

print(data_person.get("name"))
data_person.update({"email": "johndoe@example.com"})
# value = data_person.pop("age", "not age found")
print(data_person)
