from game import Game





if __name__=="__main__":
    game=Game()
    h = game.start()
    if(h==True):
        player = game.create_player()
        monster = game.choose_random_monster()
        game.battle(player, monster)
        if player.hp > 0:
            print("player won")
        else:
            print("monster wom")

