import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("USDA_API_key")

url = "https://api.nal.usda.gov/fdc/v1/foods/search"
params = {
    "api_key": api_key, "query": "chicken breast", "pageSize": 5}

response = requests.get(url, params=params)
data = response.json()

for food in data["foods"]:
    print(food["description"])
    for nutrient in food["foodNutrients"]:
        if nutrient["nutrientName"] in ["Energy", "Protein"]:
            print(" ", nutrient["nutrientName"], nutrient["value"], nutrient["unitName"])
    print()

