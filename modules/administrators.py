from data_catalog import load_catalog
from datetime import datetime, timedelta

# Counts total number of movies and tv shows in the catalog
def count_media(catalog): 
  movies = len(catalog[catalog["type"] == "Movie"])
  tv_shows = len(catalog[catalog["type"] == "TV Show"])
  return movies, tv_shows

#Counts how often each genre appears in the catalog 
def count_genres(catalog): 
  genre_counts = {}

  for genres in catalog["listed_in"]: 
    movie_genres = genres.split(",")
    for genre in movie_genres: 
      genre = genre.strip()
      if genre in genre_counts: 
        genre_counts[genre] += 1
      else: 
        genre_counts[genre] = 1 
  return genre_counts

#Count how many titles were released in each year 
def count_release_year(catalog): 
  year_counts = {}
  for year in catalog["release_year"]: 
    if year in year_counts: 
      year_counts[year] += 1
    else: 
      year_counts[year] = 1 
  return year_counts  
# Count title country association that movies were made in
def count_countries(catalog):
  country_counts = {}
  for countries in catalog["country"]:
    country_list = countries.split(",") 
    for country in country_list: 
      country = country.strip()
      if country in country_counts: 
        country_counts[country] += 1
      else: 
        country_counts[country] = 1 
  return country_counts

# Count how many titles bring to each content rating
def count_ratings(catalog): 
  rating_counts = {}
  for rating in catalog["rating"]:
    if rating in rating_counts: 
      rating_counts[rating] += 1 
    else : 
      rating_counts[rating] = 1
  return rating_counts

# Filter viewer history based on selected time period
def filter_watching_history(users, months):
  watching_history = []
  today = datetime.now()
  start_date = today - timedelta(days=months * 30)
   #Check users watch history
  for user in users: 
    for watch in user["viewing_history"]:
      watch_date = datetime.strptime(watch["date_watched"], "%Y-%m-%d")
      #only include title within period
      if watch_date >= start_date: 
        watching_history.append(watch)
  return watching_history

# See what genre user watches the most
def count_watched_genres(watching_history, catalog): 
  genre_counts = {}
  # Check watched titles
  for watch in watching_history: 
    title = watch["title"]
    #Find the title in catalog
    matching_titles = catalog[catalog["title"] == title]

    for index, row in matching_titles.iterrows(): 
      genres = row["listed_in"].split(",")
      for genre in genres: 
        genre = genre.strip()
        if genre in genre_counts: 
          genre_counts[genre] += 1
        else: 
          genre_counts[genre] = 1
    return genre_counts

# Count most watched movies and tv shows
def count_watched_media(watching_history): 
  movie_counts = {}
  #Check each watched title
  for watch in watching_history: 
    title = watch["title"]
    if title in movie_counts: 
     movie_counts[title] += 1
    else: 
      movie_counts[title] = 1
  return movie_counts

# Display most watched actors
def count_watched_actors(watching_history, catalog): 
  actor_counts = {}
  #Check each watched title
  for watch in watching_history: 
    title = watch["title"]
    #Find title in Netflix catalog
    matching_titles = catalog[catalog["title"] == title]

    for index, row in matching_titles.iterrows(): 
      actors = row["cast"].split(",")
      for actor in actors: 
        actor = actor.strip()
        if actor in actor_counts: 
          actor_counts[actor] += 1
        else:
          actor_counts[actor] = 1
    return actor_counts

# Display most watched directors
def count_watched_directors(watching_history, catalog): 
  directors_counts = {}
  #Check each watched title
  for watch in watching_history: 
    title = watch["title"]
    #Find title in Netflix catalog
    matching_titles = catalog[catalog["title"] == title]

    for index, row in matching_titles.iterrows(): 
      directors = row["director"].split(",")
      for directors in directors: 
        director = directors.strip()

        if director and director != "Unknown": 
          if directors in directors_counts: 
            directors_counts[director] += 1
          else:
            directors_counts[director] = 1
  return directors_counts

#Display genre and title combination
def count_combinations(watching_history, catalog):
  combination_counts = {}
  #Check for each watched title
  for watch in watching_history: 
      title = watch["title"]
      #Find titles in Netflix catalog
      matching_titles = catalog[catalog["title"] == title]
      for index, row in matching_titles.iterrows(): 
        genres = row["listed_in"].split(",")
        for genre in genres: 
          genre = genre.strip()
          combination = (genre, title)
          if combination in combination_counts: 
            combination_counts[combination] += 1
          else:
            combination_counts[combination] = 1
  return combination_counts

# Display genre and actor combination
def count_genre_actor(watching_history, catalog):
  combination_counts = {}
  #Check for each watched title
  for watch in watching_history: 
    title = watch["title"]
    #Find titles in Netflix catalog
    matching_titles = catalog[catalog["title"] == title]

    for index, row in matching_titles.iterrows(): 
      genres = row["listed_in"].split(",")
      actors = row["cast"].split(",")

      for genre in genres: 
        genre = genre.strip()

        for actor in actors: 
          actor = actor.strip()
          
          if actor and actor != "Unknown": 
            combination = (genre, actor)

            if combination in combination_counts: 
              combination_counts[combination] += 1
            else:
              combination_counts[combination] = 1
  return combination_counts

# Display movie and actor combination
def count_movie_actor(watching_history, catalog):
  combination_counts = {}
  #Check for each watched title
  for watch in watching_history: 
    title = watch["title"]
    #Find titles in Netflix catalog
    matching_titles = catalog[catalog["title"] == title]

    for index, row in matching_titles.iterrows(): 
      actors = row["cast"].split(",")

      for actor in actors: 
        actor = actor.strip()
          
        if actor and actor != "Unknown": 
          combination = (title, actor)

          if combination in combination_counts: 
            combination_counts[combination] += 1
          else:
            combination_counts[combination] = 1
  return combination_counts

# Display movie and director combination
def count_movie_director(watching_history, catalog):
  combination_counts = {}
  #Check for each watched title
  for watch in watching_history: 
    title = watch["title"]
    #Find titles in Netflix catalog
    matching_titles = catalog[catalog["title"] == title]

    for index, row in matching_titles.iterrows(): 
      director = row["director"].strip()
          
      if director and director != "Unknown": 
        combination = (title, director)

        if combination in combination_counts: 
          combination_counts[combination] += 1
        else:
          combination_counts[combination] = 1
  return combination_counts

# Display actor and director combination
def count_actor_director(watching_history, catalog):
  combination_counts = {}
  #Check for each watched title
  for watch in watching_history: 
    title = watch["title"]
    #Find titles in Netflix catalog
    matching_titles = catalog[catalog["title"] == title]

    for index, row in matching_titles.iterrows(): 
      actors = row["cast"].split(",")
      directors = row["director"].split(",")

      for actor in actors: 
        actor = actor.strip()

        for director in directors: 
          director = director.strip()
          
          if actor and actor != "Unknown" and director and director != "Unknown": 
            combination = (actor, director)

            if combination in combination_counts: 
              combination_counts[combination] += 1
            else:
              combination_counts[combination] = 1
  return combination_counts

# Display genre and director combination
def count_genre_director(watching_history, catalog):
  combination_counts = {}
  #Check for each watched title
  for watch in watching_history: 
    title = watch["title"]
    #Find titles in Netflix catalog
    matching_titles = catalog[catalog["title"] == title]

    for index, row in matching_titles.iterrows(): 
      genres = row["listed_in"].split(",")
      directors = row["director"].split(",")

      for genre in genres: 
        genre = genre.strip()

        for director in directors: 
          director = director.strip()
          
          if genre and director and director != "Unknown": 
            combination = (genre, director)

            if combination in combination_counts: 
              combination_counts[combination] += 1
            else:
              combination_counts[combination] = 1
  return combination_counts

if __name__ == "__main__":
    catalog = load_catalog()

    # Test how many movies and tv shows are in the dataset
    movies, tv_shows = count_media(catalog)
    print("Total Movies:", movies)
    print("Total TV Shows:", tv_shows)
    print("Total Titles:", movies + tv_shows)

    # Test which genre appears the most
    genre_counts = count_genres(catalog)
    print("\nMost Common Genres:")
    for genre, count in sorted(genre_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
        print(genre, "-", count)

    # Test release year counts for media and which has the most titles
    year_counts = count_release_year(catalog)
    print("\nMost Recent Release Years:")
    for year, count in sorted(year_counts.items(), reverse=True)[:10]:
      print(year, "-", count)

    # Test which countries have most titles
    country_counts = count_countries(catalog)
    print("\nTop Countries: ")
    for country, count in sorted(country_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(country, "-", count)

    # Test rating maturity for movies and which appear the most 
    rating_counts = count_ratings(catalog)
    print("\nMost Common Ratings: ")
    for rating, count in sorted(rating_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(rating, "-", count)

    # Test watching history for different time periods 
    from user_profile import create_users
    users = create_users(10, catalog)
    print("\nWatching History Trends: ")
    for months in [1,2,3,12]:
      watching_history = filter_watching_history(users, months)
      print("Last", months, "months:", len(watching_history), "titles watched")

    # Test most watched genres 
    watching_history = filter_watching_history(users, 12)
    genre_counts = count_watched_genres(watching_history, catalog)

    print("\nMost Watched Genres: ")
    for genre, count in sorted(genre_counts.items(), key=lambda item: item[1], reverse=True):
      print(genre, "-", count)

    # Test most watched media
    movie_counts = count_watched_media(watching_history)
    print("\nMost watched Movies and Tv Shows: ")
    for title, count in sorted(movie_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(title, "-", count)

    # Test most watchied watched actors
    actor_counts = count_watched_actors(watching_history, catalog)
    print("\nMost Watched Actors:")
    for actor, count in sorted(actor_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(actor, "-", count)

    # Test most watchied watched actors
    director_counts = count_watched_directors(watching_history, catalog)
    print("\nMost Watched Actors:")
    for director, count in sorted(director_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(director, "-", count)

    # Test most watched genre and title combo
    combination_counts = count_combinations(watching_history, catalog)
    print("\nMost Watched Genre and Movie Combinations:")
    for combination, count in sorted(combination_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(combination[0], "+", combination[1], "-", count)

    # Test most watched genre and actor combo
    genre_actor_counts = count_genre_actor(watching_history, catalog)
    print("\nMost Watched Genre and Actor Combinations:")
    for combination, count in sorted(genre_actor_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(combination[0], "+", combination[1], "-", count)

    #Test most watched actor and movie combination
    movie_actor_counts = count_movie_actor(watching_history, catalog)
    print("\nMost Watched Movie and Actor Combinations:")
    for combination, count in sorted(movie_actor_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(combination[0], "+", combination[1], "-", count)

    #Test most watched movie and director combination
    movie_director_counts = count_movie_director(watching_history, catalog)
    print("\nMost Watched and Movie and Director Combinations:")
    for combination, count in sorted(movie_director_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(combination[0], "+", combination[1], "-", count)

    #Test most watched actor and director combination
    actor_director_counts = count_actor_director(watching_history, catalog)
    print("\nMost Watched and Actor and Director Combinations:")
    for combination, count in sorted(actor_director_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(combination[0], "+", combination[1], "-", count)

    #Test most watched genre and director combination
    genre_director_counts = count_genre_director(watching_history, catalog)
    print("\nMost Watched and Genre and Director Combinations:")
    for combination, count in sorted(genre_director_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
      print(combination[0], "+", combination[1], "-", count)
