import math 

class Point:
    def __init__(self, x = 0, y = 0):
        # Initialize private coordinates
        self.__x = x
        self.__y = y

    def getx(self):
        # Return the x coordinates
        return self.__x

    def gety(self):
        # Return the y coordinates
        return self.__y

    def distance_from_point(self, point):
        # Calculate distance from another Point object
        dx = self.__x - point.getx()
        dy = self.__y - point.gety()
        return math.hypot(dx, dy)

class Triangle:
    def __init__(self, vertex1, vertex2, vertex3):
        # Store the three points in a private list
        self.__vertices = [vertex1, vertex2, vertex3]

    def perimeter(self):
        # Get the three points
        v1, v2, v3 = self.__vertices
        # Calculate the lengths of all three sides
        side1 = v1.distance_from_point(v2)
        side2 = v2.distance_from_point(v3)
        side3 = v3.distance_from_point(v1)
        # Return the sum of all sides
        return side1 + side2 + side3

# Test section
triangle = Triangle(Point(0,0), Point(1, 0), Point(0,1))
print(triangle.perimeter())