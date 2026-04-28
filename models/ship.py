from functools import total_ordering
from models.squadron import Squadron

@total_ordering
class Ship:

    __squadron: Squadron
    fleet = []

    def __init__(self, name, hp, power):
        self.name = name
        self.__hp = hp
        self.power = power
        self.__squadron = None
        Ship.fleet.append(self)

    @property
    def squadron(self) -> Squadron:
        return self.__squadron
    
    @squadron.setter
    def squadron(self, squadron: Squadron):
        self.__squadron = squadron

    @property
    def hp(self):
        return self.__hp
    
    @hp.setter
    def hp(self, v):
        if v < 0:
            self.__hp = 0
        else:
            self.__hp = v

    def attack(self, target: "Ship"):
        if self.hp == 0:
            raise Exception('The attacker cannot attack anymore')
        target._take_damage(self.power)

    def _take_damage(self, damage):
        self.hp -= damage
        if self.__hp == 0 and self.squadron != None:
            self.squadron.remove(self)


    def __str__(self):
        return f'{self.name} HP: {self.hp} | Power: {self.power}'
    
    def __gt__(self, other):
        return self.power > other.power

    def __eq__(self, other):
        return self.power == other.power