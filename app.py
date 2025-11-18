

class Player:
    def __init__(self, name,hp,atk,defense):
        self.name = name
        self.hp = hp
        self.atk = atk
        self.defense = defense
    def go_top(self):
        print("top")
    def go_left(self):
        print("left")
    def go_right(self):
        print("right")
    def go_bottom(self):
        print("bottom")

