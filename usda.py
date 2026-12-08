import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("USDA_API_KEY")

def search_food(query):
    url = "https://api.nal.usda.gov/fdc/v1/foods/search"
    params = {"api_key": api_key, "query": query, "pageSize": 1}
    data = requests.get(url, params=params).json()
    food = data["foods"][0]

    protein = 0
    calories = 0
    for nutrient in food["foodNutrients"]:
        if nutrient["nutrientName"] == "Protein":
            protein = nutrient["value"]
        if nutrient["nutrientName"] == "Energy":
            calories = nutrient["value"]

    return {"name": food["description"], "protein": protein, "calories": calories}

print(search_food("salmon"))
