import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
try:
    import streamlit as st
    API_KEY = st.secrets["USDA_API_KEY"]
except Exception:
    API_KEY = os.getenv("USDA_API_KEY")

CACHE_FILE = "foods_cache.json"
cache = {}
if os.path.exists(CACHE_FILE):
    with open(CACHE_FILE) as f:
        cache = json.load(f)

def save_cache():
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f)

def search_food(query, grams=100):
    key = f"{query}|{grams}"
    if key in cache and "carbs" in cache[key]:
        return cache[key]

    url = "https://api.nal.usda.gov/fdc/v1/foods/search"
    params = {"api_key": api_key, "query": query, "pageSize": 5}
    data = requests.get(url, params=params).json()

    for food in data["foods"]:
        protein = 0
        calories = 0
        carbs = 0
        fat = 0
        fibre = 0
        for nutrient in food["foodNutrients"]:
            if nutrient["nutrientName"] == "Protein":
                protein = nutrient["value"]
            if nutrient["nutrientName"] == "Energy" and nutrient["unitName"] == "KCAL":
                calories = nutrient["value"]
            if nutrient["nutrientName"] == "Carbohydrate, by difference":
                carbs = nutrient["value"]
            if nutrient["nutrientName"] == "Total lipid (fat)":
                fat = nutrient["value"]
            if nutrient["nutrientName"] == "Fiber, total dietary":
                fibre = nutrient["value"]
        if calories > 0:
            result = {"name": food["description"], "protein": protein * grams / 100, "calories": calories * grams / 100, "carbs": carbs * grams / 100, "fat": fat * grams / 100, "fibre": fibre * grams / 100}
            cache[key] = result
            save_cache()
            return result

    result = {"name": query, "protein": 0, "calories": 0, "carbs": 0, "fat": 0, "fibre": 0}
    cache[key] = result
    save_cache()
    return result

if __name__ == "__main__":
    print(search_food("salmon"))
    