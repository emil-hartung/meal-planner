def meal_totals(foods):
    total_protein = 0
    total_calories = 0
    for food in foods:
        total_protein += food["protein"]
        total_calories += food["calories"]
    return total_protein, total_calories

meal2 = [
    {"name": "chicken breast", "protein": 31, "calories": 165},
    {"name": "sweet potato", "protein": 3, "calories": 172},
    {"name": "broccoli", "protein": 3, "calories": 55},
]

meal3 = [
    {"name": "salmon", "protein": 26, "calories": 260},
    {"name": "brown rice", "protein": 5, "calories": 216},
    {"name": "black beans", "protein": 7, "calories": 105},
]

protein2, calories2 = meal_totals(meal2)
print(f"Meal 2 - Protein: {protein2}g, Calories: {calories2}")

protein3, calories3 = meal_totals(meal3)
print(f"Meal 3 - Protein: {protein3}g, Calories: {calories3}")
