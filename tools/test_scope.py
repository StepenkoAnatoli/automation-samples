import unittest
if __package__:
    from .scope import scope
else:
    from scope import scope


class Offer(unittest.TestCase):
    def test_two_samples(self):
        self.assertEqual(scope("csv-cleanup",3,20,4,90,5000)["current_minutes"],80)
        self.assertIn("Hebrew",scope("api-to-csv",3,20,4,90,5000)["acceptance"])
        with self.assertRaises(ValueError):
            scope("api-to-csv",3,20,4,90,-1)
