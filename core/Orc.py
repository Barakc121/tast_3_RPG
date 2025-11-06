# from core import Value_of_players
import random
class Orc:
    def __init__(self):
        self.name="monster Orc"
        self.hp=50
        self.type="Orc"
        self.speed=random.randint(0,5)
        self.power=random.randint(10,15)
        self.armor_rating=random.randint(2,8)
        self.weapon=random.choice(["knife","sword","ax"])

    def speak(self):
        print(f" the monster: {self.type},{self.name},going crazy")

    def attack(self,player):
        num=random.randint(1,20)
        if self.speed+num>player.armor_rating:
            print(f"Bool on purpose🎯")
            if self.weapon=="knife":
                num*=0.5
            if self.weapon=="sword":
                num*=1
            if self.weapon=="ax":
                num*=1.5
            player.hp-=self.power+random.randint(1,7)
        else:
            print("You have minned, now I will kill you")