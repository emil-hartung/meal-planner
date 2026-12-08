from usda import search_food
from meals import meal_totals

meal = [
    search_food("salmon", 130),
    search_food("brown rice", 150),
    search_food("black beans", 80),
]

protein, calories = meal_totals(meal)
print(meal)
print(f"Live meal - Protein: {protein}g, Calories: {calories}")
