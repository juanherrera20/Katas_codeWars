"""Create a function that returns the name of the winner in a fight between two fighters.

Each fighter takes turns attacking the other and whoever kills the other first is 
victorious. Death is defined as having health <= 0.

Each fighter will be a Fighter object/instance. See the Fighter class below in your chosen language.

Both health and damagePerAttack (damage_per_attack for python) will be integers larger than 0. You can mutate the Fighter objects.

Your function also receives a third argument, a string, with the name of the fighter that attacks first.
"""

# Class previously defined in the problem description
class Fighter(object):
    def __init__(self, name, health, damage_per_attack):
        self.name = name
        self.health = health
        self.damage_per_attack = damage_per_attack
        
    def __str__(self): return "Fighter({}, {}, {})".format(self.name, self.health, self.damage_per_attack)
    __repr__=__str__
    
# -------------- Solution ----------------------
#Define atack action
def func_atack(self, victim):
    victim.health -= self.damage_per_attack
    print(f"{self.name} attacks {victim.name}; {victim.name} now has {victim.health} health.")
    
#Add New method to the Class Fighter
Fighter.atack = func_atack


def declare_winner(fighter1, fighter2, first_attacker):
    
    while (fighter1.health > 0 and fighter2.health > 0):
        if first_attacker == fighter1.name:
            fighter1.atack(fighter2)
            first_attacker = fighter2.name
        else: 
            fighter2.atack(fighter1)
            first_attacker = fighter1.name

    return fighter1.name if fighter1.health > 0 else fighter2.name


print(declare_winner(Fighter("Lew", 10, 2), Fighter("Harry", 7, 4), "Lew"))