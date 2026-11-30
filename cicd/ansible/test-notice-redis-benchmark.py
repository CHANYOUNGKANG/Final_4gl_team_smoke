import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
s=importlib.util.spec_from_file_location("bench",Path(__file__).with_name("notice-redis-benchmark.py"))
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Tests(unittest.TestCase):
    def test_nearest_rank(self):self.assertEqual(m.stats(list(range(1,101))),(50.5,95))
    def test_one(self):self.assertEqual(m.stats([7]),(7,7))
    def test_samples(self):
        rows=[]
        with patch.object(m.candidate,"probe_request",return_value=(200,"HIT",b"x"*200)),patch.object(m.time,"sleep"):
            m.samples(1,1,2,"enabled",rows,lambda:None)
        self.assertEqual(len(rows),2);self.assertTrue(all(r[5] for r in rows))
    def test_wrong_status_stops(self):
        rows=[]
        with patch.object(m.candidate,"probe_request",return_value=(200,"FALLBACK",b"x"*200)):
            with self.assertRaises(ValueError):m.samples(1,1,10,"enabled",rows,lambda:None)
        self.assertEqual(len(rows),1);self.assertFalse(rows[0][5])
if __name__=="__main__":unittest.main()
