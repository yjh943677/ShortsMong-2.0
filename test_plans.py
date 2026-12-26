import unittest
from plans import select_plan, validate_plans
class TestPlans(unittest.TestCase):
    def test_equal_material(self):
        validate_plans()
        date=select_plan("date","20"); family=select_plan("family","40")
        self.assertEqual(date["duration"],family["duration"])
        self.assertEqual(set(date["photos"]),set(family["photos"]))
        self.assertNotEqual(date["photos"],family["photos"])
        self.assertNotEqual(date["scenes"][0]["caption"],family["scenes"][0]["caption"])
    def test_fallback(self):
        self.assertFalse(select_plan("date","50")["tailored"])
    def test_invalid(self):
        with self.assertRaises(ValueError): select_plan("other","20")
if __name__=="__main__": unittest.main()
