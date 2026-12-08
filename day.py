from usda import search_food
from meals import meal_totals

meal1 = [search_food("eggs"), search_food("greek yogurt"), search_food("oats")]
meal2 = [search_food("chicken breast"), search_food("sweet potato"), search_food("broccoli")]
meal3 = [search_food("salmon"), search_food("brown rice"), search_food("black beans")]
meal4 = [search_food("almond milk"), search_food("banana"), search_food("peanut butter")]

day_protein = 0
day_calories = 0

for meal, name in [(meal1, "Meal 1"), (meal2, "Meal 2"), (meal3, "Meal 3"), (meal4, "Meal 4")]:
    protein, calories = meal_totals(meal)
    print(f"{name} - Protein: {protein}g, Calories: {calories}")
    day_protein += protein
    day_calories += calories

print(f"Day - Protein: {day_protein}g, Calories: {day_calories}")
print("Target: 130g protein, 2600 calories")
