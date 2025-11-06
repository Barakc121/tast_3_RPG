import random
from core.goblin import Goblin
from core.Orc import Orc
from core.player import Player

class Game:
    def start(self):
        return self.show_menu()
        

    def show_menu(self):
     while True:
        user=input("Battle or exit?")
        if user =="Battle":
            return True
        if user =="exit":
            print("coward 🐰")
            return False
        else:
            print("just Battle or exit")


    def create_player(self):
        return Player(input("enter your user :"))


    def choose_random_monster(self):
        monster=random.choice(["Orc","Goblin"])
        if monster == "Goblin":
            return Goblin()
        if monster == "Orc":
            return Orc()


    def battle(self,player,monster):
        print(player.hp, monster.hp)
        player1=self.roll_dice(6)+player.speed
        monster1=self.roll_dice(6)+monster.speed
        if player1 >= monster1:
            turn=player
        else:
            turn=monster
        while player.hp > 0 and monster.hp > 0 :
            print(player.hp, monster.hp)

            if isinstance(turn,Player):
                player.attack(monster)
                print(monster.hp)
            else:
                turn=monster
                monster.attack(player)
                print(player.hp)
            
    def roll_dice(self,sides):
        return random.randint(1,sides)
    

    
# if __name__=="__main__":
#     game=Game()
#     print(game.start())