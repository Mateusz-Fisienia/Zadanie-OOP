from abc import ABC, abstractmethod

# Abstrakcja i Interfejs
class Equipment(ABC):
    def __init__(self, name, daily_rate):
        self.name = name
        self._daily_rate = daily_rate  # Enkapsulacja
        self.is_available = True

    @property
    def daily_rate(self): return self._daily_rate

    @daily_rate.setter
    def daily_rate(self, value):
        if value < 0: raise ValueError("Cena nie może być ujemna!")
        self._daily_rate = value

    @abstractmethod
    def get_type(self): pass

# Dziedziczenie
class Rod(Equipment):
    def get_type(self): return "Wędka"

class Reel(Equipment):
    def get_type(self): return "Kołowrotek"

# Klasa Rental (Kompozycja)
class Rental:
    def __init__(self, user, item):
        self.user = user
        self.item = item
        item.is_available = False

# Zarządzanie
class RentalManager:
    rentals = []
    
    @staticmethod
    def rent_item(user, item):
        RentalManager.rentals.append(Rental(user, item))
        print(f"{user} wypożyczył: {item.name}")

# Użycie
rod = Rod("Wędka Shimano", 50)
RentalManager.rent_item("Jan", rod)
