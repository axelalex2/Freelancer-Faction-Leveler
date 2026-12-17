import compile.yaml
import unittest

class TestYaml(unittest.TestCase):
    def test_parse(self):
        yaml = '''
a: 1
b: [2, 3]
'''

        result = compile.yaml._parse(yaml)

        self.assertIsInstance(result, dict)
        self.assertEqual(len(result), 2)

        self.assertIn('a', result)
        self.assertIsInstance(result['a'], int)
        self.assertEqual(result['a'], 1)

        self.assertIn('b', result)
        self.assertIsInstance(result['b'], list)
        self.assertEqual(result['b'], [2, 3])
    # def test_parse()
# class TestCsv()