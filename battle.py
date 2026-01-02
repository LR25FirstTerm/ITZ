from boss import *
from human import *
from effects import *
from artifact import *
from time import sleep

#Ошибка, если мы не найдем введеный логин в существующих
class NotInListError(Exception):
    pass

class IsNotRightError(Exception):
    pass

def not_found(x, List):
    if x not in List:
        raise NotInListError("This login doesn't exist")
    
def is_not_right(x, y):
    if x != y:
        raise IsNotRightError("This password is wrong")

class Battle:
    def __init__(self, boss, team, effect, artifact, item):
        self.boss = boss
        self.team = team
        self.effect = effect
        self.artifact = artifact
        self.item = item
        self.victory_flag = False

    def stats(self):
        print('-' * 20)
        print('Stats before the round')
        for human in self.team:
            print(human.name, ': level -', human.level, '| hp -', human.hp, '| strength - ', human.strength, '| agility -', human.agility)
        print(self.boss.name, ': level -', self.boss.level, '| hp -', self.boss.hp, '| strength -', self.boss.strength)
        print('-' * 20)
        print('\n')

    def battle(self):
        path = str(input('Choose your path (easy/medium/hard): ')) #нужно ввести уровень сложности ветки, по которой мы хотим пойти
        if path == 'easy':
            self.artifact.easy_level()
        elif path == 'medium':
            self.artifact.medium_level()
            self.boss.hp *= 1.2
            self.boss.strength *= 1.2
        elif path == 'hard':
            self.artifact.hard_level()
            self.boss.hp *= 1.5
            self.boss.strength *= 1.5
        self.stats()
        sleep(3)
        с = 1
        while self.boss.is_alive and any(human.is_alive for human in self.team):
            print(f'---Round {с}---')
            print('\n')
            с += 1
            for human in self.team:
                self.effect.buff(human)
                self.effect.debuff(human)
                human.upgrade()
                human.attack(self.boss)
            self.effect.buff(self.boss)
            self.effect.debuff(self.boss)
            self.boss.attack(random.choice(self.team))
            for human in self.team:
                if not human.is_alive:
                    self.team.remove(human)
                    print(human.name, 'is dead')
            print('\n')
            self.stats()
            sleep(3)
        if self.boss.is_alive:
            print(self.boss.name, 'won')
            print()
        else:
            print('Team won')
            print()
            self.victory_flag = True
            self.artifact.type = self.item
            self.artifact.item_name()


#создаем словарь юзеров: ключ - логин и значение - список из пароля и списка артефактов
f_users = open('users.txt', 'r+')
dict_of_users = {}
while True:
    user = f_users.readline().strip('\n')
    if not user:
        break
    user1 = user.split()
    u_login = user1[0]
    u_password = user1[1]
    list_u_artifacts = user1[2:]
    u_artifacts = ''
    if len(list_u_artifacts) > 1:
        for i in range(len(list_u_artifacts) - 1):
            u_artifacts += list_u_artifacts[i] + " "
        u_artifacts += list_u_artifacts[i + 1]
    else:
        u_artifacts = list_u_artifacts[0]
    dict_of_users[u_login] = [u_password, u_artifacts]

#Пытаемся войти в аккаунт через введённый логин и пароль
try:
    login = str(input('Write your login: '))
    not_found(login, dict_of_users.keys())
    password = str(input('Write your password: '))
    is_not_right(password, dict_of_users[login][0])
except NotInListError as error:
    print('Existence error.', error)
except IsNotRightError as error1:
    print(error1)
else:
    #мы считываем артефакты из файла в список
    f_artifacts = open('artifacts.txt', 'r+')
    artifacts = []
    for i in f_artifacts.readlines():
        artifacts.append(i.strip('\n'))

    item = random.choice(artifacts)#выбираем случайный артефакт, который достанется в случае победы

    hero1 = Priest('Priest', 1, 200, 10, 20)
    hero2 = Rogue('Rogue', 1, 100, 40, 30)
    hero3 = Warrior('Warrior', 1, 150, 30, 10)
    boss = Boss('Slug', 1, 850, 34)
    effect1 = Effects('effectniy effect')
    team = [hero1, hero2, hero3]
    art = Artifact()
    battleground = Battle(boss, team, effect1, art, item)
    battleground.battle()

    backpack = dict_of_users[login][1] #рюкзак нашего юзера
    continue_answer = str(input('Do you want to save the progress? (Yes/No): '))
    
    #сохранение нового артефакта в случае победы в битве
    if battleground.victory_flag == True:
        if continue_answer == 'Yes':
            print(f'You get {art.name}')
            print()
            artifacts.remove(item)
            backpack = backpack[0] + art.name + ';' + backpack[1:]
            dict_of_users[login][1] = backpack

            #записываем в рюкзаки новые артефакты
            f_users.seek(0)
            for key, value in dict_of_users.items():
                user = f"{key} {value[0]} {value[1]}\n"
                f_users.write(user)
            f_users.truncate()
        
    #перезаписываем в файл оставшиеся артефакты
    f_artifacts.seek(0)
    for i in range (len(artifacts) - 1):
        f_artifacts.write(artifacts[i] + '\n')
    f_artifacts.write(artifacts[i + 1])
    f_artifacts.truncate()
    f_artifacts.close()

    #проверка рюкзака
    check_backpack = str(input('Do you want to check your backpack (Yes/No): '))
    if check_backpack == 'Yes':
        print()
        backpack = backpack.replace('-', '')
        for i in backpack.strip().split(';'):
            print(i)

f_users.close()