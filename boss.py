class Boss:
    def __init__(self, name, level, hp, strength):
        self.name = name
        self.hp = hp
        self.level = level
        self.strength = strength
        self.max_hp = hp

    @property

    def is_alive(self):
        return self.hp > 0
    
    def take_damage(self, damage):
        self.hp = round(self.hp - damage, 2)

    def attack(self, target):
        damage = self.strength * (1 + self.level * 2 / 100)
        if self.hp < self.max_hp * 0.1:
            damage *= 3
        elif self.hp < self.max_hp * 0.3:
            damage *= 2
        elif self.hp < self.max_hp * 0.5:
            damage *= 1.5
        damage = round(damage, 2)
        target.take_damage(damage)

    