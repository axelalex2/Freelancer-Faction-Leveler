import compile.item
import unittest

class TestItem(unittest.TestCase):
    def test_get_item_by(self):
        items = [
            {'a': '1', 'b': '2'},
            {'a': '3', 'b': '4'},
            {'a': '5', 'b': '6'},
        ]

        result = compile.item.get_item_by(items, 'a', '1')
        self.assertEqual(result, items[0])

        result = compile.item.get_item_by(items, 'b', '6')
        self.assertEqual(result, items[2])
    # def test_get_item_by()

    def test_get_item_by_KeyError(self):
        items = [
            {'a': '1', 'b': '2'},
            {'a': '3', 'b': '4'},
            {'a': '5', 'b': '6'},
        ]

        with self.assertRaises(KeyError):
            compile.item.get_item_by(items, 'a', '7')

        with self.assertRaises(KeyError):
            compile.item.get_item_by(items, 'c', '1')
    # def test_get_item_by_KeyError()

    def test_get_items_by(self):
        items = [
            {'a': '1', 'b': '2'},
            {'a': '1', 'b': '4'},
            {'a': '5', 'b': '4'},
        ]

        result = list(compile.item.get_items_by(items, 'a', '1'))
        self.assertEqual(result, [items[0], items[1]])

        result = list(compile.item.get_items_by(items, 'b', '4'))
        self.assertEqual(result, [items[1], items[2]])

        result = list(compile.item.get_items_by(items, 'a', '7'))
        self.assertEqual(result, [])
    # def test_get_item_by()

    def test_get_items_by_KeyError(self):
        items = [
            {'a': '1', 'b': '2'},
            {'a': '1', 'b': '4'},
            {'a': '5', 'b': '4'},
        ]

        with self.assertRaises(KeyError):
            list(compile.item.get_items_by(items, 'c', '1'))
    # def test_get_item_by_KeyError()
# class TestItem()