from enemy import *
import random

class ogre(enemy):
    def __init__(self, health_points, attack_damage):
            super().__init__ ( type_of_enemy="Zombie",
                             health_points=health_points,
                             attack_damage=attack_damage)
    def talk(self):
          print(f"ogre is spreading hands with this attack_damage {self.attack_damage}")

    def speacial_attack(self):
            did_special_attack = random.random() < 0.20
            if did_special_attack:
                self.attack_damage += 4
                print("Ogre gets angry and increased attack by 4")
    
