from models.ship import Ship
class Cruiser(Ship):

    def __init__(self, name, hp, power, shield):
        super().__init__(name, hp, power)
        self.shield = shield

    def _take_damage(self, damage):
        if self.shield > 0:
            self.shield -= damage
        else:
            return super()._take_damage(damage)
        
    def __str__(self):
        return f'{super().__str__()} {self.shield}'
