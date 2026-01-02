import random

class Human:
    def __init__(self, name, level, hp, strength, agility):
        self.name = name
        self.level = level
        self.hp = hp
        self.strength = strength
        self.agility = agility

    def take_damage(self, damage):
        flag = random.randint(1, 100) <= self.agility
        if not flag:
            self.hp = round(self.hp - damage, 2)
            print(self.name, 'took', damage, 'damage')
        else:
            print(self.name, 'saved his hp')

    def attack(self, target):
        damage = round(self.strength * (1 + self.level * 2 / 100), 2)
        target.take_damage(damage)
        print(self.name, 'dealt', target.name, damage, 'damage')

    @property
    def is_alive(self):
        return self.hp > 0
    
class Priest(Human):
    def upgrade(self):
        self.hp += self.strength
        print(self.name, 'healed himself by', self.strength, 'hp')

class Rogue(Human):
    def upgrade(self):
        flag = random.randint(1, 100) <= self.agility
        if flag:
            self.agility += 10
            print(self.name, 'upgrades his agility to', self.agility)
        else:
            print(self.name, 'stayed with his agility')

class Warrior(Human):
    def upgrade(self):
        if random.randint(1, 5) == 1:
            self.strength = round(self.strength * 1,3)
            print(self.name, 'upgrades his strength to', self.strength)
        else:
            print(self.name, 'stayed with his strength')