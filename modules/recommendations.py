from data_catalog import load_catalog

# Seperate genres into categories and connect then to user watch history
# Gets users history, finds associating titles, counts them then, 
# Finds titles that user has watched and displays recommended list 

def find_user_genres(user, catalog):  
  genres = []

  for movie in user["viewing_history"]: 
    title = movie["title"]
    movie_info = catalog[catalog["title"]== title]
    for index, row in movie_info.iterrows():
      movie_genres = row["listed_in"].split(",")
      for genre in movie_genres: 
        genres.append(genre.strip())
  return genres

def count_user_genres(genres):
  total_genres = {}
  for genre in genres: 
      if genre in total_genres: 
        total_genres[genre] += 1 
      else: 
        total_genres[genre] = 1
  return total_genres

# Find recomendation for user
# Gather the titles already watched and removes them 
# Recommends title based off user genre history
def find_recomendations(user, catalog):
    genres = find_user_genres(user, catalog)
    total_genres = count_user_genres(genres)
    watched_titles = []

    for movie in user["viewing_history"]:
        watched_titles.append(movie["title"])
    recommendations = []

    for index, row in catalog.iterrows():
        movie_genres = row["listed_in"].split(",")
        result = 0

        for genre in movie_genres:
            genre = genre.strip()
            # Assigns scores based on genre history
            if genre in total_genres:
                result += total_genres[genre]
        # Sorts recommendation from highest to lowest
        # The lower the score, the lower the match
        # the higher the score, the higher the match 
        if result > 0 and row["title"] not in watched_titles:
            recommendations.append((result, row["title"]))
    recommendations.sort(reverse=True)
    return recommendations

if __name__ == "__main__":
    catalog = load_catalog()

    from user_profile import create_users

    users = create_users(10, catalog)

    # Test finding user genre 
    genres = find_user_genres(users[3], catalog)

    print("User watched genres:")
    total_genres = count_user_genres(genres)
    print(total_genres)

    # Test recommendations
    print("\nRecommended titles: ")
    recommendations = find_recomendations(users[0], catalog)

    for score, title in recommendations[:10]:
       print(title, "Result: ", score)

     
  