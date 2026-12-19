import compile.stats
import unittest

class TestStats(unittest.TestCase):
    def test_apply_stat_type_ValueError(self):
        with self.assertRaises(ValueError):
            compile.stats._apply_stat_type({}, '', 'dict')
    # def test_apply_stat_type_ValueError()

    def test_apply_stat_types(self):
        mod = {'stats': {'types': {'a': 'int', 'b': 'list[int]'}}}

        items = [
            {'a': '1', 'b': '1,2,3'},
            {'a': '2', 'b': '4,5'},
            {'a': '3', 'b': '6'},
            {'a': '4', 'b': ''},
        ]

        result = compile.stats.apply_stat_types(mod, items)

        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 4)

        self.assertEqual(result[0], {'a': 1, 'b': [1, 2, 3]})
        self.assertEqual(result[1], {'a': 2, 'b': [4, 5]})
        self.assertEqual(result[2], {'a': 3, 'b': [6]})
        self.assertEqual(result[3], {'a': 4, 'b': []})
    # def test_apply_stat_types()

    def test_calc_stat_mod(self):
        self.assertEqual(compile.stats._calc_stat_mod(-1, 0, 'lin'   , 0), -1)
        self.assertEqual(compile.stats._calc_stat_mod(-1, 0, 'exp'   , 0), -1)
        self.assertEqual(compile.stats._calc_stat_mod(-1, 0, 'exp100', 0), -1)

        self.assertEqual(compile.stats._calc_stat_mod(5, 1, 'lin', -2), 3)
        self.assertEqual(compile.stats._calc_stat_mod(5, 1, 'lin', -1), 4)
        self.assertEqual(compile.stats._calc_stat_mod(5, 1, 'lin',  0), 5)
        self.assertEqual(compile.stats._calc_stat_mod(5, 1, 'lin',  1), 6)
        self.assertEqual(compile.stats._calc_stat_mod(5, 1, 'lin',  2), 7)

        self.assertEqual(compile.stats._calc_stat_mod([3,4,5,6,7], 1, 'lin', 1), [4,5,6,7,8])

        self.assertEqual(compile.stats._calc_stat_mod(5, 2, 'lin', -2),  1)
        self.assertEqual(compile.stats._calc_stat_mod(5, 3, 'lin', -1),  2)
        self.assertEqual(compile.stats._calc_stat_mod(5, 4, 'lin',  0),  5)
        self.assertEqual(compile.stats._calc_stat_mod(5, 5, 'lin',  1), 10)
        self.assertEqual(compile.stats._calc_stat_mod(5, 6, 'lin',  2), 17)

        self.assertEqual(compile.stats._calc_stat_mod(2000, 6, 'exp', -3),    9) # 2000/6^3 = 2000/216
        self.assertEqual(compile.stats._calc_stat_mod(2000, 5, 'exp', -2),   80) # 2000/5^2 = 2000/ 25
        self.assertEqual(compile.stats._calc_stat_mod(2000, 4, 'exp', -1),  500) # 2000/4^1 = 2000/  4
        self.assertEqual(compile.stats._calc_stat_mod(2000, 3, 'exp',  0), 2000) # 2000
        self.assertEqual(compile.stats._calc_stat_mod(2000, 2, 'exp',  1), 4000) # 2000*2^1 = 2000*2
        self.assertEqual(compile.stats._calc_stat_mod(2000, 1, 'exp',  2), 2000) # 2000*1^2 = 2000*1
        self.assertEqual(compile.stats._calc_stat_mod(2000, 0, 'exp',  3),    0) # 2000*0^3 = 2000*0

        self.assertEqual(compile.stats._calc_stat_mod(2000, 6, 'exp100', -3),    0)
        self.assertEqual(compile.stats._calc_stat_mod(2000, 5, 'exp100', -2),  100)
        self.assertEqual(compile.stats._calc_stat_mod(2000, 4, 'exp100', -1),  500)
        self.assertEqual(compile.stats._calc_stat_mod(2000, 3, 'exp100',  0), 2000)
        self.assertEqual(compile.stats._calc_stat_mod(2000, 2, 'exp100',  1), 4000)
        self.assertEqual(compile.stats._calc_stat_mod(2000, 1, 'exp100',  2), 2000)
        self.assertEqual(compile.stats._calc_stat_mod(2000, 0, 'exp100',  3),    0)

        self.assertEqual(compile.stats._calc_stat_mod(49, 1, 'exp100', 0),   0)
        self.assertEqual(compile.stats._calc_stat_mod(50, 1, 'exp100', 0),   0) # idk why, but idc either
        self.assertEqual(compile.stats._calc_stat_mod(51, 1, 'exp100', 0), 100)
    # def test_calc_stat_mod()

    def test_calc_stats(self):
        mod = {'stats': {
            'factors': {
                'param_nil': 'nil',
                'param_lin': 'lin',
                'param_exp': 'exp',
                'param_100': 'exp100',
            },
            'ranges': {
                'param_lin': [3, 5],
                'param_exp': [4, 8],
                'param_100': [400, 800],
            }
        }}
        balances = {'param_lin': 1, 'param_exp': 2, 'param_100': 2}

        item_orig = {'param_lin': 4, 'param_exp': 6, 'param_100': 600}
        result = compile.stats.calc_stat(mod, item_orig, {'strength': 1}, balances, {'strength': 1})
        self.assertEqual(result, item_orig)
        self.assertIsNot(result, item_orig)

        items_orig = [
            {'param_txt': 'under', 'param_lin': 1, 'param_exp': 1, 'param_100': 174},
            {'param_txt': 'minim', 'param_lin': 2, 'param_exp': 2, 'param_100': 175},
            {'param_txt': 'middl', 'param_lin': 3, 'param_exp': 3, 'param_100': 300},
            {'param_txt': 'maxim', 'param_lin': 4, 'param_exp': 4, 'param_100': 424},
            {'param_txt': 'above', 'param_lin': 5, 'param_exp': 5, 'param_100': 425},
        ]

        result = compile.stats.calc_stats(mod, items_orig, {'strength': 1}, balances, {'strength': 2})
        expected = [
            {'param_txt': 'under', 'param_lin': 3, 'param_exp': 4, 'param_100': 400},
            {'param_txt': 'minim', 'param_lin': 3, 'param_exp': 4, 'param_100': 400},
            {'param_txt': 'middl', 'param_lin': 4, 'param_exp': 6, 'param_100': 600},
            {'param_txt': 'maxim', 'param_lin': 5, 'param_exp': 8, 'param_100': 800},
            {'param_txt': 'above', 'param_lin': 5, 'param_exp': 8, 'param_100': 800},
        ]
        self.assertEqual(result, expected)
    # def test_calc_stats()

    def test_fit_in_range(self):
        self.assertEqual(compile.stats._fit_in_range(0, [2, 4]), 2)
        self.assertEqual(compile.stats._fit_in_range(1, [2, 4]), 2)
        self.assertEqual(compile.stats._fit_in_range(2, [2, 4]), 2)
        self.assertEqual(compile.stats._fit_in_range(3, [2, 4]), 3)
        self.assertEqual(compile.stats._fit_in_range(4, [2, 4]), 4)
        self.assertEqual(compile.stats._fit_in_range(5, [2, 4]), 4)
        self.assertEqual(compile.stats._fit_in_range(6, [2, 4]), 4)

        self.assertEqual(compile.stats._fit_in_range([0, 1, 2, 3, 4, 5, 6], [2, 4]), [2, 2, 2, 3, 4, 4, 4])
    # def test_fit_in_range()

    def test_fill_placeholders(self):
        stat = "abc = <def>, <ghi>, <str(<pad>).ljust(3, '0')>"
        item_stats = {
            'abc': 123,
            'def': 456,
            'pad': 1
        }

        result = compile.stats.fill_placeholders(stat, item_stats)
        self.assertEqual(result, 'abc = 456, <ghi>, 100')
    # def test_fill_placeholders()
# class TestStats()