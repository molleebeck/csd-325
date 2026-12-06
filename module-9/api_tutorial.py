# Mollee Beck
# December 6, 2026
# Assignment: APIs
# Purpose: Test API connections, retrieve current astronaut information, and format API responses.

import requests

# Test the connection to Google
response = requests.get("http://www.google.com")

print(response.status_code)

import json

# Retrieve information about astronauts currently in space
response = requests.get("http://api.open-notify.org/astros")

print("Astronaut API Status Code:")
print(response.status_code)

# Format the API response so it is easier to read
def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)

# Display the astronaut information
print("Current Astronauts:")
jprint(response.json())


# Connect to the Studio Ghibli movie API
movie_response = requests.get("https://ghibliapi.vercel.app/films?limit=3")

# Test the movie API connection
print("\nMovie API Status Code:")
print(movie_response.status_code)

# Display the raw API response without formatting
print("\nRaw Movie API Response:")
print(movie_response.text)

# Display the movie information with formatting
print("\nFormatted Movie API Response:")
jprint(movie_response.json())