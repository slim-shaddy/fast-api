class enemy:
    #constructor in python
    def __init__(self, type_of_enemy, health_points,attack_damage):
        self.__type_of_enemy = type_of_enemy
        self.health_points = health_points
        self.attack_damage = attack_damage
    # Abstraction in python 
    def attack(self):
        print(f"I am a {self.__type_of_enemy} attack of {self.health_points}")
    def move_forward(self):
        print("Moving forward")
    def move_backward(self):
        print("Moving backward")
    def special_attack(self):
        print('ENEMY have no special attack')    
    def get_type_of_enemy(self):
        return self.__type_of_enemy
    def talk(self):
        print("HAMBAHAMBA-RAMBARAMBA")
    def special_attack(self):
        print('ENEMY have no special attack')
    
# Inheritance in the same file
# class hero(enemy):
#     def __init__(self, type_of_enemy,id,health_points,heat_points):
#         self.id = id
#         super().__init__( type_of_enemy,health_points,heat_points)
#     def attack1(self ,):
#         print(f"Attack damage {self.id} {self.health_points} {self.heat_points}")
     