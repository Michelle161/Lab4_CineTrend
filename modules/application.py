print("Running application.py")
import sys 
sys.path.append("modules")
from data_catalog import load_catalog
from search import search_catalog
from user_profile import create_users
from recommendations import find_recomendations
from administrators import count_media, count_countries, count_release_year, count_ratings
from administrators import filter_watching_history, count_watched_genres, count_watched_media
from administrators import count_watched_actors, count_watched_directors
from administrators import count_combinations, count_genre_actor, count_movie_actor
from administrators import count_movie_director, count_actor_director, count_genre_director
#load the dataset 
catalog = load_catalog()

#Create synthetic users and use first user for program
users = create_users(10, catalog)
current_user = users[0]

# Let user search the menu for a movie or tv show
def search_menu(catalog): 
  while True: 
    print("\nFind What To Watch")
    print("----------------------------")
    print("1. Title")
    print("2. Actor ")
    print("3. Director ")
    print("4. Genre ")
    print("5. Release year")
    print("6. Keyword")
    print("7. main menu ")
    print("----------------------------")
    
    choice = input("What would you like to search by? ")

    if choice == "1": 
      search_term = input ("Enter a movie or tv show: ")
      #check if user entered something
      if search_term.strip() == "":
        print("Invalid input. Please try again.")
        continue
      results = search_catalog(catalog, title=search_term)

    elif choice == "2": 
      search_term = input("Enter actor: ")
      #check if input is empty
      if search_term.strip() == "":
        print("Invalid input. Please try again.")
        continue
      results = search_catalog(catalog, actor=search_term)

    elif choice == "3": 
      search_term = input("Enter director: ")
      #check if input is empty
      if search_term.strip() == "":
        print("Invalid input. Please try again.")
        continue
      results = search_catalog(catalog, director=search_term)

    elif choice == "4": 
      search_term = input("Enter a genre: ")
      #check if input is empty
      if search_term.strip() == "":
        print("Invalid input. Please try again.")
        continue
      results = search_catalog(catalog, genre=search_term) 

    elif choice == "5":
      #check if user gave letter value is so throw error
      try: 
        year = int(input("Enter release year: "))
        results = search_catalog(catalog, year=year)  
      except ValueError: 
        print("Invalid input. Please try again.")
        continue

    elif choice == "6":
      search_term = input("Enter a keyword: ")
      #check if input is empty
      if search_term.strip() == "":
        print("Invalid input. Please try again.")
        continue
      results = search_catalog(catalog, keyword=search_term)

      #Return to the main menu 
    elif choice == "7":
      break 

      # If input is invalid display it 
    else: 
      print("Invalid choice. Please try again.")
      continue

    # Display and check the search result, first ten matching titles
    print("\nSearch Results:")
    print("Number of results:", len(results))

    if len(results) == 0: 
      print ("Your search did not have any matches.")
    else: 
      for result in results[:10]:
        print(
          result["title"], "-", result["type"], "-", result["release_year"]
        )

# only allow authorized users to view analytics
def admin_login(): 
  print("\nAdmnistrator Login")
  print("===========================")
  username = input("Enter username: ")
  password = input("Enter password: ")
  # Correct credentials for login to be authorized
  if username == "admin" and password == "CS380":
    print("\nAccess granted.")
    return True
  else: 
    print("\nAccess denied.")
    return False

# Display the most watched trends
def display_trends(title, trends):
  print("\n" + title)
  print("---------------------------")
  if not trends:
    print("No viewing history found for this time period.")
    return
  # Sort results from most watched to least watched
  sorted_trends = sorted(trends.items(), key=lambda item: item[1], reverse=True)
  # Display the top 10 results
  for item, count in sorted_trends[:10]:
    if isinstance(item, tuple):
      item = " + ".join(item)
      print(item, "-", count)
  
    
def main_menu(): 
  while True: 
    #Display menu to screen
    print("\n\n===========================")
    print("\n Welcome to CineTrend\n")
    print("===========================")
    print(" What to watch? ")
    print("---------------------------")
    print("1. Find a movie or tv show")
    print("2. Get recommendations")
    print("3. My profile")
    print("4. Administration Analytics")
    print("5. Sign Out ")
    print("===========================")

    # Get users choice
    choice = input("\nEnter your choice here: ")

    if choice =="1": 
      #open search menu 
      search_menu(catalog)

    elif choice == "2": 
      #Recommend titles based off users watch history 
      print("\nWhat We Recommend")
      print("---------------------------")
      recommendations = find_recomendations(current_user, catalog)
      if len(recommendations) == 0: 
        print("No recommendations found")
      else: 
        # Display top 10 recommendations and similarity score
        for score, title in recommendations[:10]: 
          print(title, "Similarity Score: ", score)

    elif choice == "3":
      # Display the current users information
      print("\nMy Profile ")
      print("---------------------------")
      print("Name:  ", current_user["name"])
      print("Age:    ", current_user["age"])
      print("User ID: ", current_user["user_id"])

      # Show what user watched and when 
      print("\nWatch History")
      print("---------------------------")
      for movie in current_user["viewing_history"]: 
        print(movie["title"], "-" , movie["date_watched"])

    elif choice == "4": 
      if admin_login(): 
        # Display statisctics about the catalog
        print("Going to administration analytics")
        print("\nAdministration Analytics")
        print("============================")

       #Count movies and tv shows 
        movies, tv_shows = count_media(catalog)
        print("\nMedia Oveview")
        print("---------------------------")
        print("Total Movies: ", movies)
        print("Total Tv Show: ", tv_shows)
        print("Total Titles: ", movies + tv_shows)

        year_counts = count_release_year(catalog)

        # Display 10 most recent release year
        print("\nCurrent release years")
        print("---------------------------")
        for year, count in sorted(year_counts.items(), reverse=True)[:10]:
          print(year, "-", count)

        # Display titles associated with each country
        country_counts = count_countries(catalog)
        # Display top 10 countries with most titles
        print("\nTop Countries")
        print("---------------------------")
        for country, count in sorted(country_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
          print(country, "-", count)

        # Display most common rating and how often it appears
        rating_counts = count_ratings(catalog)
        print("\nMost Common Ratings")
        print("---------------------------")
        for rating, count in sorted(rating_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
          print(rating, "-", count)

        # Display trends by time period
        print("\nChoose Trend")
        print("---------------------------")
        print("1. Last Month")
        print("2. Last 2 Months")
        print("3. Last 3 Months")
        print("4. Last 12 Months")
        choice = input("\nSelect a time period: ")

        if choice == "1":
          months = 1
        elif choice == "2":
          months = 2
        elif choice == "3":
          months = 4
        elif choice == "4":
          months = 12
      else: 
        print("Invalid choice.")
        continue

      watching_history = filter_watching_history(users,months)
      # Display individual viewing trends
      display_trends("Most Watched Genres:", count_watched_genres(watching_history, catalog))
      display_trends("Most Watched Movies and TV Shows:", count_watched_media(watching_history))
      display_trends("Most Watched Actors:", count_watched_actors(watching_history, catalog))
      display_trends("Most Watched Directors:", count_watched_directors(watching_history, catalog))

      # Display pairwise viewing trends
      display_trends("Most Watched Genre and Movie Combinations:", count_combinations(watching_history, catalog))
      display_trends("Most Watched Genre and Actor Combinations:", count_genre_actor(watching_history, catalog))
      display_trends("Most Watched Movie and Actor Combinations:", count_movie_actor(watching_history, catalog))
      display_trends("Most Watched Movie and Director Combinations:", count_movie_director(watching_history, catalog))
      display_trends("Most Watched Actor and Director Combinations:", count_actor_director(watching_history, catalog))
      display_trends("Most Watched Genre and Director Combinations:", count_genre_director(watching_history, catalog))

    # User can exit the menu 
    elif choice == "5":
      print("\nYou are now signed out.\n")
      break
    else: 
      print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()