import unittest

class SquareTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_mul(self):
        res = area(12)
        self.assertEqual(res, 144)

    def test_zero_perimeter(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter(self):
        res = perimeter(12)
        self.assertEqual(res, 48)

def area(a):
    """
        Считает площадь квадрата
        -----------------------------------------------------
            Принимаемые параметры:
                                  a (int): размер стороны a
        -----------------------------------------------------
            Возвращаемое значение:
                                  S (int): площадь квадрата
    """
    return a * a


def perimeter(a):
    """
        Считает периметр квадрата
        -----------------------------------------------------
            Принимаемые параметры:
                                  a (int): размер стороны a
        -----------------------------------------------------
            Возвращаемое значение:
                                  P (int): периметр квадрата
    """
    return 4 * a

