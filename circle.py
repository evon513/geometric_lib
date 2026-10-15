import math
import unittest

class CircleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_mul(self):
        res = area(13)
        self.assertEqual(res, math.pi*169)

    def test_zero_perimeter(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter(self):
        res = perimeter(13)
        self.assertEqual(res, 26*math.pi)

def area(r):
    """
    Считает площадь окружности
    -----------------------------------------------------
        Принимаемые параметры:
                              r (int): радиус окружности
    -----------------------------------------------------
        Возвращаемое значение:
                              S (int): площадь окружности
    """
    return math.pi * r * r


def perimeter(r):
    """
        Считает длину окружности
        -----------------------------------------------------
            Принимаемые параметры:
                                  r (int): радиус окружности
        -----------------------------------------------------
            Возвращаемое значение:
                                  L (int): длина окружности
    """
    return 2 * math.pi * r



