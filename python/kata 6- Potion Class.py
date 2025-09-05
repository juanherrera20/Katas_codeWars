"""
This is your first potion class in Hogwarts and professor gave you a homework to figure out what color potion will turn into if he'll mix it with some other potion. 
All potions have some color that written down as RGB color from [0, 0, 0] to [255, 255, 255]. To make task more complicated teacher will do few mixing and after 
will ask you for final color. Besides color you also need to figure out what volume will have potion after final mix.

Task
Based on your programming background you managed to figure that after mixing two potions colors will mix as if mix two RGB colors. For example, if you'll mix potion 
that have color [255, 255, 0] and volume 10 with one that have color [0, 254, 0] and volume 5, you'll get new potion with color [170, 255, 0] and volume 15. So you 
decided to create a class Potion that will have two properties: color (a list (a tuple in Python) with 3 integers) and volume (a number), and one method mix that 
will accept another Potion and return a mixed Potion.

"""

import math

# from math import ceil #Limitar la importación tal vez por rendimiento, no es necesario traer todo math
class Potion:
    def __init__(self, color, volume):
        self.color = color
        self.volume = volume
    
    def mix(self, other):
        volume_total = self.volume  + other.volume
        
        new_rgb = []
        
        for value1, value2 in zip(self.color, other.color):
            print (f"Valor {value1}")
            print (f"value2 {value2}")
            
            ponderate_number =  (value1 * self.volume + value2 * other.volume) / (volume_total)
    
            new_rgb.append(math.ceil(ponderate_number))
    
        print(f"New list color {new_rgb}")
        
        return Potion(tuple(new_rgb), volume_total)
        
potion1 = Potion([153, 210, 199], 32)
potion2 = Potion([135,  34,   0], 17)
potion3 = Potion([18,   19,  20], 25)

new_potion = potion1.mix(potion2)
b = potion1.mix(potion2).mix(potion3)

print(f"new potion color: {new_potion.color} ||| New volume {new_potion.volume}")
print(f"new potion color: {b.color} ||| New volume {b.volume}")