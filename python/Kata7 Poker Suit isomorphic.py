"""
Introduction
In poker, suits do not have intrinsic order or value — only the pattern of ranks and suit groupings matter when comparing hands or boards.

Problem description
We define two sets of cards (we'll call them boards) to be isomorphic if there exists a one-to-one mapping between the suits such that replacing each suit 
in the first board using this mapping produces the second board.

For example:

"Ac9d" and "Ac9d" are isomorphic (and any other board is isomorphic to itself)
"AcAh2h" and "AsAd2d" are isomorphic via mapping: c -> s, h -> d, a consistent transformation.
"AcAh2h" and "AsAc2c" are isomorphic via mapping: c -> s, h -> c
"AcAh2h" and "AsAd2c" are not isomorphic, because no single consistent mapping of suits can turn the first into the second.
"As9sJs5s4s" and "Ac9cJc5c4c" are isomorphic
"AsAh" and "Ac" are not isomorphic. Two boards of different length can never be isomorphic
The order of cards in the input doesn't matter.

"Ac9d" and "9hAs" are isomorphic

Task
Write a function that determines whether two given poker boards (represented as strings) are isomorphic.
"""

from itertools import permutations

def boards_isomorphic(s1, s2):
    if len(s1) != len(s2):
        return False

    suits = 'cdhs'
    cards1 = [s1[i:i+2] for i in range(0, len(s1), 2)]
    cards2 = [s2[i:i+2] for i in range(0, len(s2), 2)]
    cards2_sorted = sorted(cards2)

    for perm in permutations(suits):
        mapping = dict(zip(suits, perm))
        transformed = [card[0] + mapping[card[1]] for card in cards1]
        if sorted(transformed) == cards2_sorted:
            return True
    return False

# Al Final SE tenia que hacer permutaciones y probar todas las variantes

# def boards_isomorphic(s1, s2):
    
#     if len(s1) != len(s2):
#         return False
    
#     dic1 = {'c':0, 'd':0, 'h':0, 's':0}
#     dic2 = {'c':0, 'd':0, 'h':0, 's':0}
    
#     for key in dic1:
#         dic1[key] = s1.count(key)
#         dic2[key] = s2.count(key)
        
#     print(f"\n{dic1}")
#     print(dic2)

#     S1 = [s1[i:i+2] for i in range(0, len(s1), 2)]
#     S2 = [s2[i:i+2] for i in range(0, len(s2), 2)]
    
#     print(S1)
#     print(S2)
    
#     matches = {}
#     auxilary = [] #Auxilary matches
    
#     for card1,suit1 in S1:
#         # print(f"Card1: {card1}   suit1: {suit1}")
        
#         if suit1 in matches:
#             continue
         
#         for card2,suit2 in S2:
#             # print(f"Card2: {card2}   suit1: {suit2}")
            
            
#             if suit2 in matches.values():
#                 continue
            
#             if card1 == card2:
#                 if dic1[suit1] == dic2[suit2]:
#                     if s1.count(card1) == 1: #is the unique card
#                         matches[suit1] = suit2
#                         break
#                     elif (suit1,suit2) in auxilary: 
#                         matches[suit1] = suit2
#                     else:
#                         auxilary.append((suit1,suit2))
#                 else:
#                     pass
            
     
#         print("..........................")
    

    
#     for suit1,suit2 in set(auxilary):
#         # print(f"suit1: {suit1}   suit2: {suit2}")
#         if suit1 not in matches or suit2 not in matches.values():
#             matches[suit1] = suit2
            
            
#     for index,(card1,suit1) in enumerate(S1):
#         if suit1 in matches:
#             S1[index] = S1[index].replace(suit1,matches[suit1])
    
#     print("Auxilary",auxilary)
#     print(matches)
#     S1.sort()
#     S2.sort()
#     print(S1)
#     print(S2)
    
#     return S1 == S2

print(boards_isomorphic("5d3d8d5h5cJh3h9c","9c5h5c8h3h3dJd5d")) #True
print(boards_isomorphic("Kh4hTdKd6d8d","6sKsTsKc8s4c")) #True
print(boards_isomorphic("8c4s3s","4s3c8c")) #False
print(boards_isomorphic("9h6dQs6sKd","6cKs9dQc6s")) #True
print(boards_isomorphic("7sTsJd7d4c","4dJc7c7hTh")) #True
print(boards_isomorphic("Qh9s2hAh9d9cQcAc6sKs8h7d","9hAhAd2d6c9sQhKc9c7s8dQd")) #True

