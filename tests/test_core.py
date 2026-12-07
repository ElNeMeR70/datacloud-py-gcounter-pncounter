import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(sum(core.merge_gcounter({'n1': 3}, {'n1': 2, 'n2': 4}).values()), 7)
if __name__=='__main__': unittest.main()
