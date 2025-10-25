from abc import ABC, abstractmethod
import time

class Animal(ABC):
    """Abstract base class for all animals"""
    
    def __init__(self, name, habitat, speed):
        self.name = name
        self.habitat = habitat
        self.speed = speed  # km/h
        self._energy = 100
    
    @abstractmethod
    def move(self, distance):
        """Abstract method - each animal must implement its own movement"""
        pass
    
    def make_sound(self):
        """Common method that can be overridden"""
        return f"{self.name} makes a sound!"
    
    def rest(self):
        self._energy = min(100, self._energy + 30)
        return f"{self.name} rests and gains energy! ⚡ (Energy: {self._energy}%)"
    
    def _calculate_travel_time(self, distance):
        """Protected helper method"""
        if self.speed > 0:
            return distance / self.speed
        return float('inf')

class LandAnimal(Animal):
    """Animals that primarily move on land"""
    
    def __init__(self, name, habitat, speed, leg_count):
        super().__init__(name, habitat, speed)
        self.leg_count = leg_count
    
    def move(self, distance):
        travel_time = self._calculate_travel_time(distance)
        if self._energy >= 20:
            self._energy -= 20
            movement = f"🚶 {self.name} runs on {self.leg_count} legs for {distance}km!"
            time_info = f" Time: {travel_time:.1f}h" if travel_time != float('inf') else ""
            energy_info = f" (Energy: {self._energy}%)"
            return movement + time_info + energy_info
        else:
            return f"{self.name} is too tired to run! Needs rest. 💤"

class AquaticAnimal(Animal):
    """Animals that primarily move in water"""
    
    def __init__(self, name, habitat, speed, swim_style):
        super().__init__(name, habitat, speed)
        self.swim_style = swim_style
    
    def move(self, distance):
        travel_time = self._calculate_travel_time(distance)
        if self._energy >= 15:
            self._energy -= 15
            movement = f"🏊 {self.name} {self.swim_style} through the water for {distance}km!"
            time_info = f" Time: {travel_time:.1f}h" if travel_time != float('inf') else ""
            energy_info = f" (Energy: {self._energy}%)"
            return movement + time_info + energy_info
        else:
            return f"{self.name} is too tired to swim! 🌊"

class FlyingAnimal(Animal):
    """Animals that can fly"""
    
    def __init__(self, name, habitat, speed, wingspan):
        super().__init__(name, habitat, speed)
        self.wingspan = wingspan
    
    def move(self, distance):
        travel_time = self._calculate_travel_time(distance)
        if self._energy >= 25:
            self._energy -= 25
            movement = f"🦅 {self.name} soars through the sky for {distance}km!"
            time_info = f" Time: {travel_time:.1f}h" if travel_time != float('inf') else ""
            energy_info = f" (Energy: {self._energy}%)"
            return movement + time_info + energy_info
        else:
            return f"{self.name} is too tired to fly! ☁️"
    
    def make_sound(self):
        return f"🦅 {self.name} cries out from above!"

class SpecializedAnimal(Animal):
    """Animals with unique movement styles"""
    
    def __init__(self, name, habitat, speed, movement_type):
        super().__init__(name, habitat, speed)
        self.movement_type = movement_type
    
    def move(self, distance):
        travel_time = self._calculate_travel_time(distance)
        if self._energy >= 18:
            self._energy -= 18
            
            movement_emojis = {
                "slither": "🐍",
                "hop": "🐸",
                "climb": "🐒",
                "burrow": "🕳️"
            }
            
            emoji = movement_emojis.get(self.movement_type, "🎯")
            movement = f"{emoji} {self.name} {self.movement_type}s for {distance}km!"
            time_info = f" Time: {travel_time:.1f}h" if travel_time != float('inf') else ""
            energy_info = f" (Energy: {self._energy}%)"
            return movement + time_info + energy_info
        else:
            return f"{self.name} is too tired to {self.movement_type}! 💤"

# Vehicle classes demonstrating the same polymorphism principle
class Vehicle(ABC):
    """Abstract base class for vehicles"""
    
    def __init__(self, name, max_speed, fuel_type):
        self.name = name
        self.max_speed = max_speed
        self.fuel_type = fuel_type
    
    @abstractmethod
    def move(self, distance):
        pass
    
    def honk(self):
        return f"🚗 {self.name} goes 'Beep Beep!'"

class Car(Vehicle):
    def move(self, distance):
        travel_time = distance / self.max_speed
        return f"🚗 {self.name} drives on the road for {distance}km! Time: {travel_time:.1f}h"

class Plane(Vehicle):
    def move(self, distance):
        travel_time = distance / self.max_speed
        return f"✈️ {self.name} flies through the air for {distance}km! Time: {travel_time:.1f}h"
    
    def honk(self):
        return f"✈️ {self.name} is too high to honk!"

class Boat(Vehicle):
    def move(self, distance):
        travel_time = distance / self.max_speed
        return f"⛵ {self.name} sails on water for {distance}km! Time: {travel_time:.1f}h"
    
    def honk(self):
        return f"⛵ {self.name} sounds its foghorn!"

class Train(Vehicle):
    def move(self, distance):
        travel_time = distance / self.max_speed
        return f"🚂 {self.name} moves on tracks for {distance}km! Time: {travel_time:.1f}h"

# Demonstration function
def demonstrate_polymorphism():
    print("=" * 60)
    print("🎭 POLYMORPHISM CHALLENGE: MOVEMENT SIMULATOR")
    print("=" * 60)
    
    # Create animals
    cheetah = LandAnimal("Cheetah", "Savannah", 120, 4)
    dolphin = AquaticAnimal("Dolphin", "Ocean", 60, "swims gracefully")
    eagle = FlyingAnimal("Eagle", "Mountains", 160, 2.3)
    snake = SpecializedAnimal("Snake", "Desert", 5, "slither")
    kangaroo = SpecializedAnimal("Kangaroo", "Outback", 70, "hop")
    monkey = SpecializedAnimal("Monkey", "Jungle", 25, "climb")
    
    # Create vehicles
    sports_car = Car("Sports Car", 200, "Gasoline")
    jumbo_jet = Plane("Jumbo Jet", 900, "Jet Fuel")
    sailboat = Boat("Sailboat", 25, "Wind")
    express_train = Train("Express Train", 300, "Electric")
    
    # Animal demonstration
    print("\n🐾 ANIMAL MOVEMENT DEMONSTRATION")
    print("-" * 40)
    
    animals = [cheetah, dolphin, eagle, snake, kangaroo, monkey]
    
    for animal in animals:
        print(f"\n{animal.move(10)}")
        print(f"  Sound: {animal.make_sound()}")
    
    # Show energy system
    print("\n⚡ ENERGY SYSTEM DEMONSTRATION:")
    for i in range(3):
        print(f"  {cheetah.move(5)}")
    print(f"  {cheetah.rest()}")
    print(f"  {cheetah.move(5)}")
    
    # Vehicle demonstration
    print("\n\n🚗 VEHICLE MOVEMENT DEMONSTRATION")
    print("-" * 40)
    
    vehicles = [sports_car, jumbo_jet, sailboat, express_train]
    
    for vehicle in vehicles:
        print(f"\n{vehicle.move(100)}")
        print(f"  Horn: {vehicle.honk()}")
    
    # Polymorphism in action - same method, different behaviors
    print("\n\n🎯 POLYMORPHISM IN ACTION")
    print("-" * 40)
    
    # All objects in one list demonstrating polymorphism
    all_movers = animals + vehicles
    
    print("All movers demonstrate their movement:")
    print("-" * 30)
    
    for mover in all_movers:
        print(f"  → {mover.move(5)}")
    
    # Group by type and show collective movement
    print("\n\n🏃‍♂️ GROUP MOVEMENT SIMULATION")
    print("-" * 40)
    
    land_animals = [cheetah, kangaroo, monkey]
    fast_movers = [cheetah, eagle, sports_car, express_train]
    
    print("Land animals moving together:")
    for animal in land_animals:
        print(f"  {animal.move(3)}")
    
    print("\nFast movers racing (50km):")
    for mover in fast_movers:
        print(f"  {mover.move(50)}")

# Advanced feature: Movement competition
def movement_competition():
    print("\n\n🏆 MOVEMENT COMPETITION")
    print("=" * 40)
    
    competitors = [
        LandAnimal("Cheetah", "Savannah", 120, 4),
        FlyingAnimal("Peregrine Falcon", "Sky", 390, 1.2),
        Car("Formula 1 Car", 360, "Race Fuel"),
        Plane("Fighter Jet", 2400, "Jet Fuel"),
        AquaticAnimal("Sailfish", "Ocean", 110, "swims rapidly")
    ]
    
    race_distance = 100  # km
    
    print(f"Race Distance: {race_distance}km\n")
    
    results = []
    for competitor in competitors:
        travel_time = race_distance / competitor.speed if competitor.speed > 0 else float('inf')
        results.append((competitor.name, travel_time, competitor.move(race_distance)))
    
    # Sort by travel time (fastest first)
    results.sort(key=lambda x: x[1])
    
    print("🏁 RACE RESULTS:")
    for i, (name, time_taken, movement_msg) in enumerate(results, 1):
        if time_taken != float('inf'):
            print(f"{i}. {name}: {time_taken:.2f} hours - {movement_msg.split('!')[0]}")
        else:
            print(f"{i}. {name}: Cannot complete race")

if __name__ == "__main__":
    demonstrate_polymorphism()
    movement_competition()
    
    print("\n" + "=" * 60)
    print("🎉 POLYMORPHISM DEMONSTRATION COMPLETE!")
    print("=" * 60)