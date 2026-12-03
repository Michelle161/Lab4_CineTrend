import unittest
import pandas as pd
from modules.data_catalog import load_catalog 
from modules.recommendations import (
  find_user_genres, 
  count_user_genres, 
  find_recomendations
)
from modules.user_profile import (
  create_user, 
  create_users, 
  create_watching_history, 
  generate_watching_date
)

from modules.administrators import (
  count_media,
  count_genres,
  count_release_year,
  count_countries,
  count_ratings,
  filter_watching_history,
  count_watched_genres,
  count_watched_media,
  count_watched_actors,
  count_watched_directors,
  count_combinations,
  count_genre_actor,
  count_movie_actor,
  count_movie_director,
  count_actor_director,
  count_genre_director
)
from datetime import datetime, timedelta

# Group tests together and load catalog once for all tests 
class TestCineTrend(unittest.TestCase): 
  @classmethod
  def setUpClass(cls):
    cls.catalog = load_catalog()

  #create a small sample catalog for administrator tests 
  def setUp(self): 
    self.admin_catalog = pd.DataFrame([
      {"title": "Naruto", 
       "listed_in": "Anime, Action", 
       "cast": "Kate Higgins", 
       "director": "Hayato Date", 
       "type": "TV Show", 
       "country": "Japan", 
       "rating": "TV-14", 
       "release_year": 2002
       }, 
       {"title": "Grown Ups", 
        "listed_in": "Comedies", 
        "cast": "Adam Sandler", 
        "director": "Dennis Dugan", 
        "type": "Movie", 
        "country": "United States", 
        "rating": "PG-13",
        "release_year": 2010
        }, 
        {"title": "Jaws", 
         "listed_in": "Thrillers", 
         "cast": "Robert Shaw", 
         "director": "Steven Spielberg",
         "type": "Movie",
         "country": "United States",
         "rating": "PG",
         "release_year": 1975
         }
    ])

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

  #Test finding genres from users watch history
  def test_find_user_genre(self): 
    user = {
      "viewing_history": [
        {"title": "Naruto"}
      ]
    }
    genres = find_user_genres(user, self.catalog)
    self.assertGreater(len(genres), 0)

  #Test counting how many times each genre appears
  def test_count_user_genres(self): 
    genres = ["Comedies", "Dramas", "Comedies"]

    result = count_user_genres(genres)
    self.assertEqual(result["Comedies"], 2)
    self.assertEqual(result["Dramas"], 1)

    #Test if recommendations include watches titles
  def test_find_recommendations(self): 
    user = {
      "viewing_history": [
        {"title": "Naruto"}
      ]
    }

    recommendations = find_recomendations(user, self.catalog)
    recommended_titles = [title for score, title in recommendations]

    self.assertGreater(len(recommendations), 0)
    self.assertNotIn("Naruto", recommended_titles)

  # Test creating one user 
  def test_create_user(self): 
    user = create_user()

    self.assertIn("name", user)
    self.assertIn("age", user)
    
  #Test creating multiple users
  def test_create_users(self): 
    users = create_users(3, self.catalog)

    self.assertEqual(len(users), 3)
    self.assertEqual([user["user_id"] for user in users], [1,2,3])

    for user in users: 
      self.assertEqual(len(user["viewing_history"]), 5)

  # Test create watching history
  def test_create_watching_history(self): 
    history = create_watching_history(self.catalog, 5)

    self.assertEqual(len(history), 5)

    for event in history: 
      self.assertIn("title", event)
      self.assertIn("date_watched", event)

  #Test generating watching dates
  def test_generate_watching_date(self): 
    watch_date = datetime.strptime(
      generate_watching_date(), "%Y-%m-%d"
    )
    self.assertLessEqual(watch_date, datetime.now())
    self.assertGreaterEqual(
      watch_date, datetime.now() - timedelta(days=366)
    )

  #Test counting how many titles each title was watched
  def test_count_watched_genres(self): 

    #Create a watching history with repeated titles
    watching_history = [
      {"title": "Naruto"}, 
      {"title": "Grown Ups"},
      {"title": "Jaws"}
    ]

    #Count how many times each title appears
    result = count_watched_genres(watching_history, self.admin_catalog)

    #Expected number of views for each title
    expected = {
      "Anime":1, 
      "Comedies":1, 
      "Action": 1, 
      "Thrillers": 1
    }

    #Compare the actual result with the expexted result 
    self.assertEqual(result, expected)

#Test counting actors in each title was watched
  def test_count_watched_actors(self): 

    #Create a watching history with repeated titles
    watching_history = [
      {"title": "Naruto" }, 
      {"title": "Grown Ups"},
      {"title": "Jaws"}
    ]

    #Count how many times each title appears
    result = count_watched_actors(watching_history, self.admin_catalog)

    #Expected number of views for each title
    expected = {
      "Adam Sandler":1, 
      "Robert Shaw":1, 
      "Kate Higgins": 1, 
    }

    #Compare the actual result with the expexted result 
    self.assertEqual(result, expected)

  #Test counting how many times an author appears
  def test_count_watched_directors(self): 

    #Create a watching history with repeated titles
    watching_history = [
      {"title": "Naruto" }, 
      {"title": "Grown Ups"},
      {"title": "Jaws"}
    ]

    #Count how many times each title appears
    result = count_watched_directors(watching_history, self.admin_catalog)

    #Expected number of views for each title
    expected = {
      "Hayato Date":1, 
      "Dennis Dugan":1, 
      "Steven Spielberg": 1, 
    }

    #Compare the actual result with the expexted result 
    self.assertEqual(result, expected)

 #Test counting movies and tv shows in catalog
  def test_count_media(self): 

    #Count the movies and tv shows in the sample catalog
    result = count_media(self.admin_catalog)
    #Expected number of movies and tv shows
    expected = (2,1)

    #Compare the actual result with the expexted result 
    self.assertEqual(result, expected)

#Test counting how many times each title was watched
  def test_count_watched_media(self): 
 
    #Create a watching history with repeated titles
    watching_history = [
      {"title": "Naruto" }, 
      {"title": "Grown Ups"},
      {"title": "Naruto" },
      {"title": "Jaws"},
      {"title": "Grown Ups"},
      {"title": "Naruto" }
    ]
 
    #Count how many times each title appears
    result = count_watched_media(watching_history)
 
    #Expected number of views for each title
    expected = {
       "Naruto":3, 
       "Grown Ups":2, 
       "Jaws": 1, 
    }
 
    #Compare the actual result with the expexted result 
    self.assertEqual(result, expected)

  #Test counting how often each genre appears in catalog
  def test_count_genres(self): 
    #Count the genres in the sample catalog
    result = count_genres (self.admin_catalog)

    #Expected number of titles for each genre
    expected = {
      "Anime": 1, 
      "Action": 1, 
      "Comedies": 1, 
      "Thrillers": 1
    }

    #Compare the actual result with the expected result 
    self.assertEqual(result, expected)

  #Test counting titles released each year
  def test_count_release_year(self): 
    #Count titles by release year
    result = count_release_year(self.admin_catalog)

    #Expected number of titles for each year
    expected = {
      2002: 1, 
      2010: 1,
      1975: 1
    }

    #Compare the actual result with the expected result 
    self.assertEqual(result, expected)

  #Test counting how often each country appears
  def test_count_countries(self): 
    #Count countries in the sample catalog
    result = count_countries(self.admin_catalog)

    #Expected number of titles associated with each country 
    expected = {
      "Japan": 1, 
      "United States": 2
    }
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected)

  #Test counting how many titles belong to each rating 
  def test_count_ratings(self): 
    #Count the ratings in the sample catalog
    result = count_ratings(self.admin_catalog)

    #Expected number of titles for each rating
    expected = {
      "TV-14": 1, 
      "PG-13": 1, 
      "PG":1
    }
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected)

  #Test filtering watching history by months
  def test_filter_watching_history(self): 

    #create users with different watch dates 
    users = [
      {
        "viewing_history": [
          {"title": "Naruto", "date_watched": "2026-11-25"}, 
          {"title": "Jaws", "date_watched": "2025-11-25"}
        ]
      }
    ]

    #Get titles watched within the last month
    result = filter_watching_history(users, 1)

    #Only the recent title should be included
    expected = [
      {"title": "Naruto", "date_watched": "2026-11-25"}
    ]
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected)

  #Test counting genre and title combinations
  def test_count_combinations(self): 
    #Create a watching history with repeated titles
    watching_history = [
      {"title": "Naruto"}, 
      {"title": "Grown Ups"}, 
      {"title": "Naruto"}
    ]

    #count combinations 
    result = count_combinations(watching_history, self.admin_catalog)

    #Expected number of times each combination  appears
    expected = {
      ("Anime", "Naruto"): 2, 
      ("Action", "Naruto"): 2, 
      ("Comedies", "Grown Ups"): 1
    }
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected) 

  #Test counting genre and actor combinations
  def test_count_genre_actor(self):
    watching_history = [
      {"title": "Naruto"}, 
      {"title": "Grown Ups"}, 
      {"title": "Naruto"}
    ]
    #count combinations 
    result = count_genre_actor(watching_history, self.admin_catalog)

    #Expected number of times each combination  appears
    expected = {
      ("Anime", "Kate Higgins"): 2, 
      ("Action", "Kate Higgins"): 2, 
      ("Comedies", "Adam Sandler"): 1
    }
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected) 

  #Test counting movie and actor combinations
  def test_count_movie_actor(self):
    watching_history = [
      {"title": "Naruto"}, 
      {"title": "Grown Ups"}, 
      {"title": "Naruto"}
    ]
    #count combinations 
    result = count_movie_actor(watching_history, self.admin_catalog)

    #Expected number of times each combination  appears
    expected = {
      ("Naruto", "Kate Higgins"): 2, 
      ("Grown Ups", "Adam Sandler"):1
    }
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected) 

  # Test counting movie and director combinations
  def test_count_movie_director(self):
    watching_history = [
      {"title": "Naruto"}, 
      {"title": "Grown Ups"}, 
      {"title": "Naruto"}, 
      {"title": "Jaws"}
    ]
    #count combinations 
    result = count_movie_director(watching_history, self.admin_catalog)

    #Expected number of times each combination  appears
    expected = {
      ("Naruto", "Hayato Date"): 2, 
      ("Grown Ups", "Dennis Dugan"):1, 
      ("Jaws", "Steven Spielberg"): 1
    }
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected)

 # Test counting movie and director combinations
  def test_count_actor_director(self):
    watching_history = [
      {"title": "Naruto"}, 
      {"title": "Grown Ups"}, 
      {"title": "Naruto"},
      {"title": "Jaws"}
    ]
    #count genre and title combinations 
    result = count_actor_director(watching_history, self.admin_catalog)

    #Expected number of times each combination  appears
    expected = {
      ("Kate Higgins", "Hayato Date"): 2, 
      ("Adam Sandler", "Dennis Dugan"):1, 
      ("Robert Shaw", "Steven Spielberg"): 1
    }
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected)

   # Test counting genre and director combinations
  def test_count_genre_director(self):
    watching_history = [
      {"title": "Naruto"}, 
      {"title": "Grown Ups"}, 
      {"title": "Naruto"},
      {"title": "Jaws"}
    ]
    #count combinations 
    result = count_genre_director(watching_history, self.admin_catalog)

    #Expected number of times each combination  appears
    expected = {
      ("Anime", "Hayato Date"): 2,
      ("Action", "Hayato Date"): 2, 
      ("Comedies", "Dennis Dugan"):1, 
      ("Thrillers", "Steven Spielberg"): 1
    }
    #Compare the actual result with the expected result 
    self.assertEqual(result, expected)

if __name__ == "__main__": 
  unittest.main()