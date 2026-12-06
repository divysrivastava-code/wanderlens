import unittest
from engine import plan

class Tests(unittest.TestCase):
    def test_limits(self):
        c = {"minutes":60,"cost":10,"transfer_minutes":10}
        self.assertEqual(len(plan([c,c],1,"solo",100,100)["unscheduled"]),1)
    def test_profile(self):
        a = {"name":"a","minutes":60,"cost":0}
        b = {"name":"b","minutes":60,"cost":0,"profiles":["parents"]}
        self.assertEqual(plan([a,b],1,"parents",60,0)["days"][0]["activities"][0]["name"],"b")
    def test_budget(self):
        self.assertEqual(len(plan([{"minutes":1,"cost":20}],1,"solo",60,10)["unscheduled"]),1)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            plan([],0,"solo",60,10)
