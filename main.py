from src.domain.house import House

house1 = House(
    title = "Piso en Abando",
    price = 200000,
    pmc = 135000,
    area_m2 = 60,
    rooms = 2,
    bathrooms = 1,
    neighborhood = "Abando",
    url = "https://example1.compile"
)

print(house1.price_per_m2())

if house1.is_expensive(250000):
    
    print (house1.title, "is expensive")
    
else:

    print (house1.title, "is not so expensive")
    
print(house1)

# ---------------------------------------------------------------
# TEST
# ---------------------------------------------------------------

# Simulated data
data = {
    "title": "Piso en Indautxu",
    "price": 320000,
    "pmc": 240000,
    "area_m2": 85,
    "rooms": 3,
    "bathrooms": 2,
    "neighborhood": "Indautxu",
    "url": "https://example.com"
}

# Convert to Object
house = House.from_dict(data)

# Convert back
print(house.to_dict())