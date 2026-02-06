import random
from abc import ABC, abstractmethod


class Character(ABC):
    def __init__(self, name, hp, damage, defense):
        self.name = name
        self.hp = hp
        self.damage = damage
        self.defense = defense

    def is_alive(self):
        return self.hp > 0

    @abstractmethod
    def attack(self, other):
        pass

    def take_damage(self, dmg):
        reduced = max(dmg - self.defense, 0)
        self.hp -= reduced
        print(f"{self.name} {reduced} damage oldi. HP: {self.hp}")


class Warrior(Character):
    def attack(self, other):
        dmg = self.damage + random.randint(5, 15)
        print(f"{self.name} sword bilan urdi!")
        other.take_damage(dmg)


class Mage(Character):
    def attack(self, other):
        crit = random.random() < 0.3
        dmg = self.damage * 2 if crit else self.damage
        print(f"{self.name} fireball tashladi!")
        other.take_damage(dmg)


class Assassin(Character):
    def attack(self, other):
        dodge = random.random() < 0.2
        if dodge:
            print(f"{self.name} dodge qildi!")
            return
        dmg = self.damage + 20
        print(f"{self.name} stealth attack!")
        other.take_damage(dmg)


def battle(a, b):
    while a.is_alive() and b.is_alive():
        a.attack(b)
        if b.is_alive():
            b.attack(a)
        print("-" * 20)


w = Warrior("Warrior", 120, 20, 5)
m = Mage("Mage", 90, 25, 3)

battle(w, m)
