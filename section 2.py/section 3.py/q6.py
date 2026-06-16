cities = ["Delhi", "Mumbai", "Bhopal", "Indore", "Pune","Jaipur","Lucknow","chennai"]
print("First 4 cities:", cities[:4])
print("Last 4 cities:", cities[:-4])
cities.append("Hyderabad")
print("After Adding:", cities)
cities.pop(0)
print("After Removing First City:", cities)
city_tuple = tuple(cities)
print("Tuple:", city_tuple)
