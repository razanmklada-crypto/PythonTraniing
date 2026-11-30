cities = ["Lod", "Haifa", "Jerusalem", "London", "Rome"]

longest_city = ""

for city in cities:
    if len(city) > len(longest_city):
        longest_city = city

print(longest_city)