import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("USDA_API_KEY")

def search_food(query, grams=100):
    url = "https://api.nal.usda.gov/fdc/v1/foods/search"
    params = {"api_key": api_key, "query": query, "pageSize": 5}
    data = requests.get(url, params=params).json()

    for food in data["foods"]:
        protein = 0
        calories = 0
        for nutrient in food["foodNutrients"]:
            if nutrient["nutrientName"] == "Protein":
                protein = nutrient["value"]
            if nutrient["nutrientName"] == "Energy" and nutrient["unitName"] == "KCAL":
                calories = nutrient["value"]
        if protein > 0 and calories > 0:
            return {"name": food["description"], "protein": protein * grams / 100, "calories": calories * grams / 100}

    return {"name": query, "protein": 0, "calories": 0}

if __name__ == "__main__":
    print(search_food("greek yogurt"))
    print(search_food("rice cakes"))

