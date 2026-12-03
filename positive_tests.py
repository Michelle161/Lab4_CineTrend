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

#Test valud search inputs to make sure CineTrend can find matching titles
class TestPositiveSearch (unittest.TestCase): 
  #Reload dataset just once for entire test class 
  @classmethod
  def setUpClass(cls): 
    #Load the dataset before running the tests
    cls.catalog = load_catalog()

  # Check that searching for existing movie title returns results
  def test_valid_title_search(self): 
    results = search_title(self.catalog,  "Naruto")
    self.assertGreater(len(results), 0)

  # Check that searching for a director in the dataset returns matching titles
  def test_valid_director_search(self): 
    results = search_director(self.catalog, "Guillermo del Toro")
    self.assertGreater(len(results), 0)

 # Check that searching for actor returns titles they are in 
  def test_valid_actor_search(self): 
    results = search_actor(self.catalog, "Adam Sandler")
    self.assertGreater(len(results), 0)

# Check that searching for a release year returns titles from that year
  def test_valid_year_search(self): 
    results = search_year(self.catalog, 2004)
    self.assertGreater(len(results), 0)

    # Make sure every result has requested year
    for result in results: 
      self.assertEqual(result["release_year"], 2004)

  #Check that searching by genre finds titles in that category
  def test_valid_genre_search(self): 
    results = search_genre(self.catalog, "Documentaries")
    self.assertGreater(len(results), 0)

  # Check that searching by keyword finds the title containing keyword
  def test_valid_keyword_search(self): 
    results = search_keyword(self.catalog, "love")
    self.assertGreater(len(results), 0)    

  # Check that results match both genres
  def test_valid_two_genre_search(self): 
    results = search_genre_and(self.catalog, "Thrillers", "Dramas")
    self.assertGreater(len(results), 0)

  # Check that combining genre and uear returns matching titles
  def test_valid_combined_search(self):  
    results = search_catalog(self.catalog, genre="Drama", year = 2004)
    self.assertGreater(len(results), 0)

    # Verify that the returned titles match both search conditions
    for result in results: 
      self.assertEqual(result["release_year"], 2004)
      self.assertIn("drama", result["listed_in"].lower())

# Run the test file seperatley 
if __name__ == "__main__":
  unittest.main()