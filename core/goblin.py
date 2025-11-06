import random

class Goblin:
    def __init__(self):
        self.name="monster Goblin"
        self.hp=20
        self.type="Goblin"
        self.speed=random.randint(5,10)
        self.power=random.randint(5,10)
        self.armor_rating=1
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




# bonus
    # def run_away():
    #     pass
# if __name__=="__main__":
#     goblin=Goblin()
#     print(goblin.weapon)
    