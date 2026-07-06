class House:
    
    def __init__(
        self,
        title,
        price,
        pmc,
        area_m2,
        rooms,
        bathrooms,
        neighborhood,
        url,
    ):
        self.title = title
        self.price = price
        self.pmc = pmc
        self.area_m2 = area_m2
        self.rooms = rooms
        self.bathrooms = bathrooms
        self.neighborhood = neighborhood
        self.url = url
        
    # Printable Info
    
    def __str__(self):
        return (
            f"{self.title}\n"
            f"{self.price} €\n"
            f"{self.pmc} €\n"
            f"{self.area_m2} m2\n"
            f"{self.rooms}\n"
            f"{self.bathrooms}\n"
            f"{self.neighborhood}\n"
            f"{self.url}\n"
            f"{self.price_per_m2()} €/m2"
        )
        
    # Object to dictionary
        
    def to_dict(self):
        
        return {
            "title": self.title,
            "price": self.price,
            "pmc": self.pmc,
            "area_m2": self.area_m2,
            "rooms": self.rooms,
            "bathrooms": self.bathrooms,
            "neighborhood": self.neighborhood,
            "url": self.url
        }
        
    @classmethod #This method works with the class, not the object # that's why cls instead of self
    def from_dict(cls, data):
        return cls(
            title = data["title"],
            price = data["price"],
            pmc = data["pmc"],
            area_m2 = data["area_m2"],
            rooms = data["rooms"],
            bathrooms = data["bathrooms"],
            neighborhood = data["neighborhood"],
            url = data["url"]
        )

        
    def price_per_m2(self):
        
        return f"{self.price / self.area_m2:.2f}"
    
    def is_expensive(self, limit):
        
        return self.price > limit
    