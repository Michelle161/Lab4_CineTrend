from data_catalog import load_catalog

#Search by title 
def search_title(catalog, search_term): 
  results = []
#Iterate through the dataset
  for index, row in catalog.iterrows(): 
    #if title is found, add row to result list
    if search_term.lower() in row["title"].lower(): 
      results.append(row)
#Check all rows beforer returning result
  return results


#Search by director
def search_director(catalog, search_term): 
  results = []

  for index, row in catalog.iterrows(): 
    if search_term.lower() in row["director"].lower(): 
      results.append(row)
  return results

#Search by actor
def search_actor(catalog, search_term): 
  results = []

  for index, row in catalog.iterrows(): 
    if search_term.lower() in row["cast"].lower(): 
      results.append(row)
  return results

#Search by release year 
def search_year(catalog, year): 
  results = []

  for index, row in catalog.iterrows(): 
    if row["release_year"] == year:  
      results.append(row)

  return results

# Search by genre
def search_genre(catalog, search_term): 
  results = []

  for index, row in catalog.iterrows(): 
    if search_term.lower() in row ["listed_in"].lower(): 
      results.append(row)
  return results

#Search by keyword in the description
def search_keyword(catalog, search_term): 
  results = []

  for index, row in catalog.iterrows(): 
    if search_term.lower() in row ["description"].lower(): 
      results.append(row)
  return results

def search_genre_and(catalog, first_genre,second_genre):
  results = []

  for index, row in catalog.iterrows(): 
    first_match = first_genre.lower() in row["listed_in"].lower()
    second_match = second_genre.lower() in row["listed_in"].lower()
    #check if at least one is true
    if first_match and second_match: 
      results.append(row)

  return results

#Search function 
def search_catalog(catalog, genre=None, year=None, actor=None, director=None, title=None, keyword=None): 
  results = []
  for index, row in catalog.iterrows():
    matches = True
    if genre is not None: 
      if genre.lower() not in row ["listed_in"].lower():
        matches = False
    if year is not None: 
      if row["release_year"] != year:
        matches = False 
    if actor is not None: 
      if actor.lower() not in row ["cast"].lower(): 
        matches = False
    if director is not None: 
      if director.lower() not in row["director"].lower(): 
        matches = False
    if title is not None: 
      if title.lower() not in row["title"].lower(): 
        matches = False
    if keyword is not None: 
      if keyword.lower() not in row["description"].lower(): 
        matches = False
    if matches: 
      results.append(row)
  return results

#Test the search feature
if __name__ == "__main__": 
  catalog = load_catalog()

  results = search_title(catalog,"Naruto")

  for result in results: 
    print(result["title"])    

  print("\nDirector Search: ")
  results = search_director(catalog, "Guillermo del Toro")

  for result in results: 
    print(result["title"])

  print("\nActor Search: ")
  results = search_actor(catalog, "james franco")
  
  for result in results: 
    print(result["title"])

  print("\nRelease Year Search: ")
  results = search_year(catalog, 2020)
  print("Number of results:", len(results))

  for result in results[:10]: 
    print(result["title"], "-", result["release_year"])

  print("\nGenre Search: ")
  results = search_genre(catalog, "Documentaries")
  print("Number of results: ", len(results))
  for result in results[:10]:
    print(result["title"], result["listed_in"])

  print ("\nKeyword Search: ")
  results = search_keyword(catalog, "interview")
  print("Number of results:", len(results))

  for result in results[:10]:
    print(result["title"], "-", result["description"])

  print ("\nGenre OR search  ")
  results = search_genre_and(catalog, "Dramas", "Thrillers")
  print("Number of results: ", len(results))

  for result in results[:10]:
    print(result["title"],"-", result["listed_in"])

    #Test search function
    print("\nSearch Genre")
    results = search_catalog(catalog, genre = "Action")
    print ("Results: ", len(results))

    print("\nSearch Year")
    results = search_catalog(catalog, year=2020)
    print ("Results: ", len(results))

    print("\nSearch Genre and Year")
    results = search_catalog(catalog, genre = "Action", year=2020)
    print ("Results: ", len(results))

    print("\nActor Search: ")
    results = search_catalog(catalog, actor = "Adam Sandler")
    print("Number of results: ", len(results))
    for result in results[:10]:
      print(result["title"])

    print("\nActor and Comedy Search: ")
    results = search_catalog(catalog, actor = "Adam Sandler", genre = "comedies")
    print("Number of results: ", len(results))
    for result in results[:10]:
      print(result["title"], "-", result["listed_in"])

    #Test search by director
    print("\nDirector Search:")
    results = search_catalog(catalog, director = "Guillermo del Toro")
    print("Number of results: ", len(results))
    for result in results:
      print(result["title"], "-", result["director"])

    #Test search by title
    print("\nTitle Search: ")
    results = search_catalog(catalog, title = "Hellboy")
    print("Number of results: ", len(results))
    for result in results:
      print(result["title"])

    #Test search by keyword
    print("\nKeyword Search: ")
    results = search_catalog(catalog, keyword = "love")
    print("Number of results", len(results))
    for result in results[:10]:
      print(result["title"])

    #Test two combined filter search
    print("\nCombined Two filter Search: ")
    results = search_catalog(catalog, keyword = "love", year = 2004, )
    print("Number of results", len(results))
    for result in results[:10]:
      print(result["title"], "-", result["release_year"])

    #Test two combined filter search
    print("\nCombined Three Filter Search: ")
    results = search_catalog(catalog, keyword = "love", year = 2004,genre = "Comedies" )
    print("Number of results", len(results))
    for result in results[:10]:
      print(result["title"], "-", result["release_year"])
