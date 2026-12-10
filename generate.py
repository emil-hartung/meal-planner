import sqlite3
from meals import meal_totals

def get_foods(sql):
    conn = sqlite3.connect("foods.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(sql)
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows

def scale(food, grams):
    return {
        "name": food["name"],
        "protein": food["protein"] * grams / 100,
        "calories": food["calories"] * grams / 100,
        "carbs": food["carbs"] * grams / 100,
        "fat": food["fat"] * grams / 100,
        "fibre": food["fibre"] * grams / 100,
    }

proteins = get_foods("SELECT * FROM foods WHERE protein >= 15 ORDER BY protein * 1.0 / calories DESC LIMIT 5")
carbs = get_foods("SELECT * FROM foods WHERE carbs >= 20 AND carbs <= 40 AND calories < 200 ORDER BY carbs DESC LIMIT 5")
vegs = get_foods("SELECT * FROM foods WHERE calories < 50 ORDER BY fibre DESC LIMIT 5")
fats = get_foods("SELECT * FROM foods WHERE fat >= 50 ORDER BY fat DESC LIMIT 5")

print("Proteins:", [f["name"] for f in proteins])
print("Carbs:", [f["name"] for f in carbs])
print("Veg:", [f["name"] for f in vegs])
print("Fats:", [f["name"] for f in fats])
print()

day = {"Meal 1": [], "Meal 2": [], "Meal 3": [], "Meal 4": []}
for i, meal_name in enumerate(day):
    day[meal_name] = [
        scale(proteins[i % len(proteins)], 120),
        scale(carbs[i % len(carbs)], 350),
        scale(vegs[i % len(vegs)], 100),
        scale(fats[i % len(fats)], 10),
    ]

totals = {"protein": 0, "calories": 0, "carbs": 0, "fat": 0, "fibre": 0}
for name, foods in day.items():
    meal = meal_totals(foods)
    print(f"{name} - Protein: {meal['protein']:.1f}g, Calories: {meal['calories']:.1f}, Carbs: {meal['carbs']:.1f}g, Fat: {meal['fat']:.1f}g, Fibre: {meal['fibre']:.1f}g")
    for food in foods:
        print(f"  - {food['name']} - {food['protein']:.1f}g protein, {food['calories']:.1f} kcal")
    for key in totals:
        totals[key] += meal[key]

print(f"Day - Protein: {totals['protein']:.1f}g, Calories: {totals['calories']:.1f}, Carbs: {totals['carbs']:.1f}g, Fat: {totals['fat']:.1f}g, Fibre: {totals['fibre']:.1f}g")
print("Target: 130g protein, 2600 calories, 408g carbs, 50g fat, 50g fibre")
