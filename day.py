from usda import search_food
from meals import meal_totals

def print_day(day, label, cronometer):
    day_protein = 0
    day_calories = 0
    print(label)
    for name, items in day.items():
        foods = [item if isinstance(item, dict) else search_food(item[0], item[1]) for item in items]
        protein, calories = meal_totals(foods)
        print(f"{name} - Protein: {protein}g, Calories: {calories}")
        day_protein += protein
        day_calories += calories
    print(f"Day - Protein: {day_protein}g, Calories: {day_calories}")
    print("Target: 130g protein, 2600 calories")
    print(f"Cronometer {label}: {cronometer}")
    print()

training_day = {
    "Meal 1": [("almond milk unsweetened", 300), ("greek yogurt plain nonfat", 100), ("mixed berries", 150), ("honey", 10), ("egg raw", 112), ("sourdough bread", 50), ("red bell pepper raw", 150), ("kimchi", 70)],
    "Meal 2": [("chicken thigh", 60), ("spinach", 100), ("brown rice cooked", 90), ("sweet potato", 215), ("broccoli", 100), ("olive oil", 5)],
    "Pre-Workout": [("rice cakes lightly salted", 27), ("greek yogurt plain nonfat", 210), ("banana raw", 100), ("honey", 15)],
    "Intra-Workout": [{"name": "Dextrose", "protein": 0, "calories": 183}],
    "Meal 3": [("salmon canned sockeye", 80), ("brown rice cooked", 210), ("black beans canned drained", 80), ("carrots", 100)],
    "Meal 4": [("almond milk unsweetened", 450), ("kiwi", 250), ("rolled oats dry", 30), ("chia seeds", 7), ("honey", 15)],
}

rest_day = {
    "Meal 1": [("almond milk unsweetened", 300), ("greek yogurt plain nonfat", 100), ("mixed berries", 150), ("honey", 10), ("egg raw", 112), ("sourdough bread", 50), ("red bell pepper raw", 150), ("kimchi", 70)],
    "Meal 2": [("chicken thigh", 80), ("spinach", 100), ("brown rice cooked", 180), ("sweet potato", 300), ("broccoli", 200), ("olive oil", 5)],
    "Meal 3": [("salmon canned sockeye", 120), ("brown rice cooked", 390), ("black beans canned drained", 80), ("carrots", 100)],
    "Meal 4": [("almond milk unsweetened", 450), ("kiwi", 250), ("rolled oats dry", 30), ("chia seeds", 7), ("honey", 15)],
}

print_day(training_day, "Training Day", "131.7g protein, 2612 calories")
print_day(rest_day, "Rest Day", "134.4g protein, 2601 calories")
