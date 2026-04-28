# from models.ship import Ship


# ship1 = Ship('X-Wing', 700, 130)
# ship2 = Ship('Tie Fighter', 600, 130)

# while ship1.hp > 0 and ship2.hp > 0:
#     ship1.attack(ship2)
#     ship2.attack(ship1)

# for ship in Ship.fleet:
#     print(ship)

# print(ship2 >= ship1)

# from models import Student
# from models.fraction import Fraction

# st = Student('Ly', 'Khun')

# st.lastname = 'Person'

# print(Fraction(1,3) + Fraction(8,7))
# print(1 + Fraction(1,3))

from models.ship import Ship
from models.cruiser import Cruiser
from models.squadron import Squadron

rebels = Squadron('Rebels') 
empire = Squadron('Empire') 

ship1 = Ship('X Wing Luke', 100, 110)
ship2 = Ship('X Wing Biggs', 100, 110)
ship3 = Ship('X Wing Wedge', 100, 110)

rebels.add(ship1)
rebels.add(ship2)
rebels.add(ship3)
ship4 = Cruiser('Croiseur interstellaire', 500, 112, 1000)
rebels.attack_together(ship4)

print(ship4)

