import unittest
import pandas as pd
from modules.data_catalog import load_catalog

# Group tests together
class TestCineTrend(unittest.TestCase): 

  # Load the catalog
  def test_load_catalog(self): 
    catalog = load_catalog()
    self.assertIsInstance(catalog, pd.DataFrame)

  # Test total titles
  def test_total_titles(self): 
    catalog = load_catalog()
    self.assertEqual(len(catalog), 8807)

  # Test total columns 
  def test_total_colums(self): 
    catalog = load_catalog()
    self.assertEqual(len(catalog.columns), 12)

  # Test missing values
  def test_missing_values(self):
    catalog = load_catalog()
    missing_values = catalog.isnull().sum().sum()
    self.assertEqual(missing_values, 0)

  # Test missing values based on director
  def test_unknown_values(self):
    catalog = load_catalog()
    unknown_count = (catalog["director"] == "Unknown").sum()
    self.assertGreater(unknown_count, 0)


if __name__ == "__main__": 
  unittest.main()