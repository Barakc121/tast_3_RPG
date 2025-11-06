import random
# class Value_of_players:
#     def __init__(self,name,hp,speed,power,armor_rating):
#         self.name=name
#         self.hp=hp
#         self.speed=speed
#         self.power=power
#         self.armor_rating=armor_rating

class Player:
    def __init__(self, name):
        self.name=name
        self.hp=50
        self.speed=random.randint(5,10)
        self.power=random.randint(5,10)
        self.armor_rating=random.randint(5,15)
        self.profession=random.choice(["cure","fighter"])
        self.name_player()
        if self.profession == 'fighter':
            self.power += 2

    def name_player(self):
        if self.profession =="cure":
            self.hp+=10


    def speak(self):
        print(f"The actor's name is : {self.name}")


    def attack(self,monster):
        num=random.randint(1,20)
        if self.speed+num>monster.armor_rating:
            print(f"Bool on purpose🎯")
            monster.hp-=(self.power+random.randint(1,6))
        else:
            print("You have minned, now I will kill you👹")



# if __name__=="__main__":
#     player=Player()
#     print(player.speak)