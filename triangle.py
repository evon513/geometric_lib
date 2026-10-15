import unittest

class TriangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_mul(self):
        res = area(10,4)
        self.assertEqual(res, 20)

    def test_zero_perimeter(self):
        res = perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_perimeter(self):
        res = perimeter(12,5,13)
        self.assertEqual(res, 30)


def area(a, h):
    """
        Считает площадь треугольника
        -----------------------------------------------------
            Принимаемые параметры:
                                  a (int): размер основания a
                                  h (int): размер высоты h
        -----------------------------------------------------
            Возвращаемое значение:
                                  S (int): площадь треугольника
    """
    return a * h / 2

def perimeter(a, b, c):
    """
        Считает периметр треугольника
        -----------------------------------------------------
            Принимаемые параметры:
                                  a (int): размер первой стороны
                                  b (int): размер второй стороны
                                  c (int): размер третьей стороны
        -----------------------------------------------------
            Возвращаемое значение:
                                  P (int): периметр треугольника
    """
    return a + b + c
