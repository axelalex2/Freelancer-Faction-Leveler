import compile.csv
import unittest

class TestCsv(unittest.TestCase):
    def test_parse(self):
        csv = [
            'a,b',
            '1,"2"',
            '3,"4,5"'
        ]

        result = compile.csv._parse(csv)

        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 2)

        self.assertIsInstance(result[0], dict)
        self.assertEqual(result[0], {'a': '1', 'b': '2'})

        self.assertIsInstance(result[1], dict)
        self.assertEqual(result[1], {'a': '3', 'b': '4,5'})
    # def test_parse()
# class TestCsv()