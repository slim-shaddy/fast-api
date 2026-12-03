
from zombie import *
from ogre import *
from Hero import *
from Weapon import *
from enemy import *


def battle(e1: enemy, e2: enemy):

    e1.talk()
    e2.talk()

    while e1.health_points > 0 and e2.health_points > 0:

        print("----------------")

        e1.special_attack()
        e2.special_attack()

        print(f"{e1.get_type_of_enemy()} : {e1.health_points} HP")
        print(f"{e2.get_type_of_enemy()} : {e2.health_points} HP")

        e2.attack()
        e1.health_points -= e2.attack_damage

        if e1.health_points <= 0:
            break

        e1.attack()
        e2.health_points -= e1.attack_damage

        print("-----------------")

    if e1.health_points > 0:
        print(f"{e1.get_type_of_enemy()} wins!")
    else:
        print(f"{e2.get_type_of_enemy()} wins!")


def hero_battle(hero: Hero, opponent: enemy):

    while hero.health_points > 0 and opponent.health_points > 0:

        print("----------------")

        print(f"Hero: {hero.health_points} HP")
        print(f"{opponent.get_type_of_enemy()}: {opponent.health_points} HP")

        opponent.attack()
        hero.health_points -= opponent.attack_damage

        if hero.health_points <= 0:
            break

        hero.attack()
        opponent.health_points -= hero.attack_damage

        print("-----------------")

    if hero.health_points > 0:
        print("Hero wins!")
    else:
        print(f"{opponent.get_type_of_enemy()} wins!")


zombie = zombie(10, 9)
ogre = ogre(20, 555)
hero = Hero(10, 1)

hero_battle(hero, zombie)
