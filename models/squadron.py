class Squadron:
    def __init__(self, name):
        self.__name = name
        self.__members = []

    def add(self, ship):
        if ship.squadron != None:
            ship.squadron.remove(ship)
        self.__members.append(ship)
        ship.squadron = self

    def remove(self, ship):
        ship.squadron = None
        self.__members.remove(ship)

    def attack_together(self, target):
        for ship in self.__members:
            ship.attack(target)

    def __str__(self):
        return '\n'.join([str(m) for m in self.__members])
    
