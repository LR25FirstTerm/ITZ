import random

class Artifact:
    def __init__(self):
        self.rarity = str()
        self.type = str()
        self.r_chance = random.randint(1, 100)
        self.t_chance = random.randint(1, 2)
        self.name = str()

    def easy_level(self):
        if self.r_chance >= 99:
            self.rarity = 'legendary'
        elif self.r_chance >= 85:
            self.rarity = 'epic'
        elif self.r_chance >= 60:
            self.rarity = 'rare'
        else:
            self.rarity = 'common'
        
    def medium_level(self):
        if self.r_chance >= 96:
            self.rarity = 'legendary'
        elif self.r_chance >= 80:
            self.rarity = 'epic'
        elif self.r_chance >= 50:
            self.rarity = 'rare'
        else:
            self.rarity = 'common'

    def hard_level(self):
        if self.r_chance >= 89:
            self.rarity = 'legendary'
        elif self.r_chance >= 70:
            self.rarity = 'epic'
        elif self.r_chance >= 30:
            self.rarity = 'rare'
        else:
            self.rarity = 'common'

    def item_name(self):
        self.name = self.rarity + ' ' + self.type