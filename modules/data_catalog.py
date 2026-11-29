import pandas as pd
from pathlib import Path


# Load the Netflix dataset
def load_catalog():
    # Find the CSV file inside the data folder
    project_folder = Path(__file__).resolve().parent.parent
    file_path = project_folder / "data" / "netflix_titles.csv"
    catalog = pd.read_csv(file_path)

    # Clean up data: Replace missing information with "Unknown"
    columns_to_clean = [
        "director",
        "cast",
        "country",
        "date_added",
        "rating",
        "duration"
    ]

    for column in columns_to_clean:
        catalog[column] = catalog[column].fillna("Unknown")

    return catalog


# Test the function
if __name__ == "__main__":
    catalog = load_catalog()

    print("Total titles:", len(catalog))
    print("\nMissing values after cleaning:")
    print(catalog.isnull().sum())
