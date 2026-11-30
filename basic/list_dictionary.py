# - Lists:
cities = ["London" , "Paris" , "Rome" , "Lod" , "New-York" , "Haifa"]
nums = [23 , 45 , 33 , 55 , 0 , 99 , 56]
for city in cities:
    if "-" in city:
        continue
    l = len(city)
    print (f"in city {city} there are {l} char's")

city_second = cities[1]

my_list = cities[1:3]
before_last = cities[-2]
l = len(cities)

cities.append("Tel-Aviv")
cities.insert(4 , "Dalia")
cities.remove("Tel-Aviv")
cities.index("Paris")
cities.count("Lod")
print(cities)

# - Dictionary:
dic_example = {
    "first_name" : "Leo" ,
    "last_name" : "Messi" ,
    "age" : 44
}
dic_example["new_age"] = 55
age = dic_example.get("age") #age = 44
age_1 = dic_example.get("age1" , 33)
dic_example_city = dic_example["age"] #another option to get value from dic
l_dic = len(dic_example)
print("test end")