# Mollee Beck
# November 29, 2026
# Assignment: Test Cases
# Purpose: Test the city_country function to make sure it
# returns the expected city and country string.

import unittest
from city_functions import city_country


class CityCountryTest(unittest.TestCase):
    """Tests for the city_country function."""

    def test_city_country(self):
        """Test that the city and country are formatted correctly."""
        result = city_country("Santiago", "Chile")
        self.assertEqual(result, "Santiago, Chile")


if __name__ == "__main__":
    unittest.main()