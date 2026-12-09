
# Watchlist Manager

# Create a list of dictionaries
watchlist = [
    {"title": "Stranger Things", "genre": "Sci-Fi", "watched": False},
    {"title": "The Office", "genre": "Comedy", "watched": True},
    {"title": "Breaking Bad", "genre": "Drama", "watched": True},
    {"title": "The Last of Us", "genre": "Action", "watched": False}
]

# Function to display all shows
def show_all():
    print("=== Complete Watchlist ===")

    # Loop through each dictionary in the watchlist
    for item in watchlist:

        # Access dictionary values using the title and genre keys
        print(f"Title: {item['title']} | Genre: {item['genre']}")


# Function to display pending shows
def show_pending():
    print("\n=== Pending Watchlist ===")

    # Loop through each dictionary in the watchlist
    for item in watchlist:

        # Access the watched key to check if the show is incomplete
        if item["watched"] == False:

            # Access and display the title and genre values
            print(f"Title: {item['title']} | Genre: {item['genre']}")


# Call both functions to display the results
show_all()
show_pending()
