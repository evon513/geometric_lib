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
    return a * b 

def perimeter(a, b): 
    return a + b 
