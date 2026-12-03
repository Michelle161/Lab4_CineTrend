import unittest 

from modules.data_catalog import load_catalog
from modules.search import ( 
  search_title, 
  search_director, 
  search_actor, 
  search_year, 
  search_genre, 
  search_keyword, 
  search_genre_and, 
  search_catalog
)

#Test valud search inputs with incorrect inputs 
class TestNegativeSearch (unittest.TestCase): 
  #Reload dataset just once for entire test class 
  @classmethod
  def setUpClass(cls): 
    #Load the dataset before running the tests
    cls.catalog = load_catalog()

  #Test searching for a title that does not exist
  def test_invalid_title_search(self): 
    results = search_title(self.catalog, "jgjkgnsfd3263!")
    self.assertEqual(len(results), 0)

  #Test searching for a director that does not exist
  def test_invalid_director_search(self): 
    results = search_director(self.catalog, "jgjkgnsfd3263! few")
    self.assertEqual(len(results), 0) 

  #Test searching for an actor that does not exist
  def test_invalid_actor_search(self): 
    results = search_actor(self.catalog, "jgjkgnsfd3263! few")
    self.assertEqual(len(results), 0)

  #Test searching for a year with no matching titles
  def test_invalid_year_search(self): 
    results = search_year(self.catalog, 1800)
    self.assertEqual(len(results), 0)

  #Test searching for a genre that does not exist
  def test_invalid_genre_search(self): 
    results = search_genre(self.catalog, "dsamkg341")
    self.assertEqual(len(results), 0)

  #Test searching for a keyword that does not exist
  def test_invalid_keyword_search(self): 
    results = search_keyword(self.catalog, "fjgnkjdfnjnf23r4")
    self.assertEqual(len(results), 0)

  #Test searching with filters that should not match anything 
  def test_invalid_combined_search(self): 
    results = search_catalog(self.catalog, genre = "fjgnkjdfnjnf23r4", year=1800)
    self.assertEqual(len(results), 0)

if __name__ == "__main__": 
  unittest.main()