import math
side = int(input())
length = int(input())
breadth = int(input())
radius = int(input())
base = int(input())
height = int(input())
Square = side * side
print(f"Area of Square={Square}")
Rectangle = length * breadth
print(f"Area of Rectangle={Rectangle}")
Circle = math.floor(math.pi * radius ** 2 * 100) / 100
print(f"Area of Circle={Circle:.2f}")
Triangle = int (1/2 *(base * height))
print(f"Area of Triangle={Triangle}")
