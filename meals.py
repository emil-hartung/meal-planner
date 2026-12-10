def meal_totals(foods):
    totals = {"protein": 0, "calories": 0, "carbs": 0, "fat": 0, "fibre": 0}
    for food in foods:
        for key in totals:
            totals[key] += food.get(key, 0)
    return totals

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

if __name__ == "__main__":
    meal2_totals = meal_totals(meal2)
    meal3_totals = meal_totals(meal3)
    print(f"Meal 2 - Protein: {meal2_totals['protein']}g, Calories: {meal2_totals['calories']}")
    print(f"Meal 3 - Protein: {meal3_totals['protein']}g, Calories: {meal3_totals['calories']}")