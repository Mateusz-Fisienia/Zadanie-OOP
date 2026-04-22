using System;
using System.Collections.Generic;

// Abstrakcja
public abstract class Equipment {
    public string Name { get; set; }
    private decimal _rate;
    public decimal Rate { 
        get => _rate; 
        set => _rate = value < 0 ? 0 : value; // Walidacja
    }
    public bool IsAvailable { get; set; } = true;
    public abstract string GetType();
}

// Dziedziczenie
public class Rod : Equipment {
    public override string GetType() => "Wędka";
}

// Klasa Rental (Kompozycja)
public class Rental {
    public string User { get; set; }
    public Equipment Item { get; set; }
}

// Zarządzanie
public static class RentalManager {
    public static List<Rental> Rentals = new List<Rental>();
    
    public static void RentItem(string user, Equipment item) {
        Rentals.Add(new Rental { User = user, Item = item });
        item.IsAvailable = false;
        Console.WriteLine($"{user} wypożyczył: {item.Name}");
    }
}

// Użycie
class Program {
    static void Main() {
        var myRod = new Rod { Name = "Wędka Shimano", Rate = 50 };
        RentalManager.RentItem("Jan", myRod);
    }
}
