# IBM Test Example 1, Encontrar los bits en 1 de un número y mandar sus posiciones y las veces que aparece


def getOneBits(n):
    #Convert the number "n" to bynary
    binary_representation = bin(n)[2:]
    # Find the positions
    results = [(i + 1) for i, elemeto in enumerate(binary_representation) if elemeto == '1']
    # Insert the count of '1's at the beginning of the results list
    results.insert(0, binary_representation.count('1'))
    return results
    
    
print(getOneBits(161))  