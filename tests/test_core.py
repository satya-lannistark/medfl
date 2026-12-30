import unittest
from lab.core import run,aggregate
class CoreTests(unittest.TestCase):
    def test_weighted_average(self):
        self.assertEqual(aggregate([([1.,2.],1),([3.,4.],3)]),[2.5,3.5])
    def test_reproducibility(self):
        a=run({"rounds":8});b=run({"rounds":8})
        self.assertEqual(a,b)
        self.assertGreater(a["federated_accuracy"],.65)
        self.assertEqual(len(a["rounds"]),8)
    def test_bounds(self):
        with self.assertRaises(ValueError):run({"rounds":0})
