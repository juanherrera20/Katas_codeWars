# Ejercicio Code wars

# numbers = [ 1, 2, 3]
# c = 6


# def find_a_b(numbers, c):
#     for x in numbers:
#         print(f"numbers: {numbers}")
#         print(f"X: {x}")
        
        
#         newnumbers = numbers.copy()
#         newnumbers.remove(x)
#         print(f"newnumbers: {newnumbers}")
#         for n in newnumbers:
#             print(f"n: {n}")
            
#             print(x * n)
#             if x * n == c:
#                 newlist = [x, n]
#                 return newlist
    
               



# print(find_a_b(numbers, c))
  

# Ejercicio 2 Code wars whitespace

# string = "\n"
# def whitespace(string):
    
#     if string == "":
#         return True
#     else:
#         return string.isspace()

# print(whitespace(string))


#Ejercicio 3 Code wars: Perimeter of Triangle

class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
class Point :
    def __init__(self, x, y):
        self.x = x
        self.y = y

triangle = Triangle(Point(10,10), Point(40, 10), Point(15, 50))

def triangle_perimeter(triangle):
    print(f"triangle: {triangle.a.x}")
    print(f"triangle: {triangle.a.y}")

    def calculate (point_1, point_2):
        return (abs(point_1.x - point_2.x) ** 2 + abs(point_1.y - point_2.y) ** 2) ** 0.5

    return calculate(triangle.a, triangle.b) + calculate(triangle.b, triangle.c) + calculate(triangle.c, triangle.a)
    

print(triangle_perimeter(triangle))