import unittest

class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_mul(self):
        res = area(10, 10)
        self.assertEqual(res, 100)

    def test_zero_perimeter(self):
        res = perimeter(10, 0)
        self.assertEqual(res, 10)

    def test_perimeter(self):
        res = perimeter(120, 10)
        self.assertEqual(res, 260)


def area(a, b):
    """
        Считает площадь прямоугольника
        -----------------------------------------------------
            Принимаемые параметры:
                                  a (int): размер стороны a
                                  b (int): размер стороны b
        -----------------------------------------------------
            Возвращаемое значение:
                                  S (int): площадь прямоугольника
    """
    return a * b * 2

def perimeter(a, b):
    """
        Считает периметр прямоугольника
        -----------------------------------------------------
            Принимаемые параметры:
                                  a (int): размер стороны a
                                  b (int): размер стороны b
        -----------------------------------------------------
            Возвращаемое значение:
                                  P (int): периметр прямоугольника
    """
    return a + b + a + b

