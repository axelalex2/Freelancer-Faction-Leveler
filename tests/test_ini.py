import compile.ini
import unittest

class TestIni(unittest.TestCase):
    def test_parse(self):
        ini = [
            '[Simple]',
            'paramA = 1',
            'paramB = 2, 3',
            '',
            '[Redefine]',
            'paramC = 4',
            'paramC = 5, 6',
        ]

        result = compile.ini._parse(ini)

        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 2)

        self.assertIsInstance(result[0], dict)
        self.assertEqual(result[0]['name'], 'Simple')
        self.assertEqual(result[0]['config'], {'paramA': ['1'], 'paramB': ['2, 3']})

        self.assertIsInstance(result[1], dict)
        self.assertEqual(result[1]['name'], 'Redefine')
        self.assertEqual(result[1]['config'], {'paramC': ['4', '5, 6']})
    # def test_parse()
# class TestIni