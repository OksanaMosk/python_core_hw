
class Rectangle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.area = self.x * self.y

    def __add__(self, other):
        return self.area + other.area
    def __sub__(self, other):
        return self.area - other.area
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    def __ne__(self, other):
        return self.x != other.x or self.y != other.y
    def __gt__(self, other):
        return self.area > other.area
    def __lt__(self, other):
        return self.area < other.area
    def __len__(self):
        return (self.x + self.y)*2


    def __str__(self):
        return str(self.__dict__)

rectangle1 = Rectangle(5, 4)
rectangle2 = Rectangle(2, 3)
result_add = rectangle1 + rectangle2
print(result_add)
result_sub = rectangle1 - rectangle2
print(result_sub)
result_eq = rectangle1 == rectangle2
print(result_eq)
result_ne = rectangle1 != rectangle2
print(result_ne)
result_gt = rectangle1 > rectangle2
print(result_gt)
result_lt = rectangle1 < rectangle2
print(result_lt)
result_len1=len(rectangle1)
print(result_len1)
result_len2=len(rectangle2)
print(result_len2)




# python task3_1.py