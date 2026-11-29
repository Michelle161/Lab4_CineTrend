import random
from data_catalog import load_catalog
from datetime import datetime, timedelta

#Generate synthetic user watching patterns

# Names and ages to use for generation
names = ["Leticia", "Lizeth", "Karen", "Anthony", "Antonio"]
ages = [18, 20, 22, 24, 26, 50, 52, 54, 56, 58, 60, 62]

# Create user with dictionary
def create_user(): 
  user = {
    "name": random.choice(names),
    "age": random.choice(ages)
  }
  return user

# Create multiple users 
def create_users(number_of_users, catalog):
  users = []
  # Create a unique id for users
  for i in range(number_of_users): 
    user = create_user()
    user["user_id"] = i + 1
    user["viewing_history"] = create_watching_history(catalog, 5)
    users.append(user)
  return users 

# Create viewer history
# Randomly selects an stores row from the dataset
# Eliminates duplicates
def create_watching_history(catalog, number_of_titles): 
  watching_history = []

  selected_titles = catalog.sample(number_of_titles)
  for index, row in selected_titles.iterrows(): 
    watching_event = { 
      "title": row["title"], 
      "date_watched": generate_watching_date()
    }
    watching_history.append(watching_event)
  return watching_history

# Create viewer date within the past year
# Watching patterns dated randomly
def generate_watching_date(): 
  today = datetime.now()
  random_date = random.randint(0, 365)
  watch_date = today - timedelta(days=random_date)

  return watch_date.strftime("%Y-%m-%d")


#Test
if __name__ == "__main__": 
  #load the dataset
  catalog = load_catalog()

#Test user creation
  users = create_users(10, catalog)

  for user in users:
    print(user)

#Test viewer history creation
  print("\nViewer watch history: ")
  history = create_watching_history(catalog, 10)
  for title in history: 
    print(title)
  
