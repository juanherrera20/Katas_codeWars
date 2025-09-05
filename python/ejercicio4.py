
import math

from decimal import Decimal

numero = Decimal(765400.21)


def redondear (numero):
    
    print(numero % 100)
  
    return Decimal(math.ceil(numero / 100) * 100) 


print( f"Numero final: {redondear(numero)}")
print( type(redondear(numero)) )