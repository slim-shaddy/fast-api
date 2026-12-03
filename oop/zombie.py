from enemy import *
import random

class zombie(enemy):
    def __init__(self, health_points, attack_damage):
        super().__init__ ( type_of_enemy="Zombie",
                         health_points=health_points,
                         attack_damage=attack_damage)

    def talk(self):
        print("*Grawling*")

    def spread_disease(self):
        print(f"{self.get_type_of_enemy()} is spreading disease")

    def speacial_attack(self):
        did_special_attack = random.random() < 0.50
        if did_special_attack:
            self.health_points += 2
            print("Zombie regenrated 2power")