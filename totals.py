foods = [
    {"name": "chicken breast", "protein": 31, "calories": 165},
    {"name": "brown rice", "protein": 5, "calories": 216},
    {"name": "black beans", "protein": 7, "calories": 105},
]

total_protein = 0
total_calories = 0

for food in foods:
    total_protein += food["protein"]
    total_calories += food["calories"]

print(f"Protein: {total_protein}g")
print(f"Calories: {total_calories}")

if total_protein >= 40:
    print("Protein target hit")
else:
    print("Need more protein")
