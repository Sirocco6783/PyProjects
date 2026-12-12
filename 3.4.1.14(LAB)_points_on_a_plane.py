import math

class Point:
    def __init__(self, x=0.0, y=0.0):
        # Initialize private coordinates
        self.__x = x
        self.__y = y

    def getx(self):
        # Return the x-coordinate
        return self.__x

    def gety(self):
        # Return the y-coordinate
        return self.__y

    def distance_from_xy(self, x, y):
        # Calculate distance from another (x, y) coordinate
        dx = self.__x - x
        dy = self.__y - y
        return math.hypot(dx, dy)

    def distance_from_point(self, point):
        # Calculate distance from another Point object
        return self.distance_from_xy(point.getx(), point.gety())

# Test section
point1 = Point(0, 0)
point2 = Point(1, 1)
print(point1.distance_from_point(point2))
print(point2.distance_from_xy(2, 0))