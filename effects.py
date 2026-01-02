import random

class Effects:
    def __init__(self, name):
        self.name = name
    
    def buff(self, target):
        if random.randint(1, 10) <= 3:
            target.level += 1
            print(target.name, 'raised his level with', self.name)
    
    def debuff(self, target):
        if random.randint(1, 10) == 10 and target.level > 1:
            target.level -= 1
            print(target.name, 'lowered his level with', self.name)
