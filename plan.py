from usda import search_food
from meals import meal_totals

meal = [
    search_food("salmon"),
    search_food("brown rice"),
    search_food("black beans"),
]

protein, calories = meal_totals(meal)
print(meal)
print(f"Live meal - Protein: {protein}g, Calories: {calories}")
