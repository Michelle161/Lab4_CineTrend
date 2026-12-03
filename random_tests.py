import unittest 
import random
from modules.data_catalog import load_catalog
from modules.search import ( 
  search_title, 
  search_director, 
  search_actor, 
  search_year, 
  search_genre
)

#Number of random test cases to run
NUM_RANDOM_TESTS = 10

#Test seaches using randomly selected inputs
class TestRandomSearch(unittest.TestCase): 

  @classmethod
  def setUpClass(cls):
    #Load the catalog once for all tests
    cls.catalog = load_catalog()

    #Use fixed seed so random tests are repeatable 
    cls.random = random.Random(42)

  #Test random titles that actually exist
  def test_random_valid_titles(self): 
    titles = self.catalog["title"].dropna().tolist()

    for i in range(NUM_RANDOM_TESTS): 
      title = self.random.choice(titles)
      results = search_title(self.catalog, title)
      self.assertGreater(len(results), 0)

  #Test random years that exist in the dataset
  def test_random_valid_years(self): 
    years = self.catalog["release_year"].dropna().unique().tolist()

    for i in range(NUM_RANDOM_TESTS): 
      year = self.random.choice(years)
      results = search_year(self.catalog, year)
      self.assertGreater(len(results), 0)

  #Test random genres that exist in the dataset
  def test_random_valid_genres(self): 
    genres = []

    for listed_in in self.catalog["listed_in"].dropna(): 
      genres.extend([genre.strip() for genre in listed_in.split(",")])
    genres = list(set(genres))

    for i in range (NUM_RANDOM_TESTS): 
      genre = self.random.choice(genres)
      results = search_genre(self.catalog, genre)
      self.assertGreater(len(results), 0)

  #Test random titles that should not exist
  def test_random_invalid_titles(self): 
    for i in range(NUM_RANDOM_TESTS): 
      title = "FakeMovie" + str(self.random.randint(100000, 999999))
      results = search_title(self.catalog, title)
      self.assertEqual(len(results), 0)

  #Test random directors that should not exist
  def test_random_invalid_directors(self): 
    for i in range (NUM_RANDOM_TESTS): 
      director = "FakeDirector" + str(self.random.randint(100000, 999999))
      results = search_director(self.catalog, director)
      self.assertEqual(len(results), 0)

  #Test for random actors that should not exist
  def test_random_invalid_actors(self): 
    for i in range(NUM_RANDOM_TESTS): 
      actor = "FakeActor" + str(self.random.randint(100000, 999999))
      results = search_actor(self.catalog, actor)
      self.assertEqual(len(results), 0)

if __name__ == "__main__":
  
  unittest.main()