# Mollee Beck
# November 29, 2026
# Assignment: Test Cases
# Purpose: Create a city and country function and use unit tests
# to verify that the function returns the expected results.

def city_country(city, country, population=None, language=None):
    """Return city, country, and optional population and language."""
    result = f"{city}, {country}"

    if population is not None:
        result += f" - population {population}"

    if language is not None:
        result += f", {language}"

    return result


print(city_country("Santiago", "Chile"))

print(city_country("Tokyo", "Japan", 14000000))

print(city_country("Paris", "France", 2100000, "French"))