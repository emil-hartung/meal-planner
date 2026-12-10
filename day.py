from usda import search_food
from meals import meal_totals

def print_day(day, label, cronometer, target_carbs, target_fat):
    totals = {"protein": 0, "calories": 0, "carbs": 0, "fat": 0, "fibre": 0}
    print(label)
    for name, items in day.items():
        foods = [item if isinstance(item, dict) else search_food(item[0], item[1]) for item in items]
        meal = meal_totals(foods)
        print(f"{name} - Protein: {meal['protein']:.1f}g, Calories: {meal['calories']:.1f}, Carbs: {meal['carbs']:.1f}g, Fat: {meal['fat']:.1f}g, Fibre: {meal['fibre']:.1f}g")
        for key in totals:
            totals[key] += meal[key]
    print(f"Day - Protein: {totals['protein']:.1f}g, Calories: {totals['calories']:.1f}, Carbs: {totals['carbs']:.1f}g, Fat: {totals['fat']:.1f}g, Fibre: {totals['fibre']:.1f}g")
    print(f"Target: 130g protein, 2600 calories, {target_carbs}g carbs, {target_fat}g fat, 50g fibre")
    print(f"Cronometer {label}: {cronometer}")
    print()

training_day = {
    "Meal 1": [("almond milk unsweetened", 300), ("greek yogurt plain nonfat", 100), ("mixed berries", 150), ("honey", 10), ("egg raw", 112), ("sourdough bread", 50), ("red bell pepper raw", 150), ("kimchi", 70)],
    "Meal 2": [("chicken thigh", 60), ("spinach", 100), ("brown rice cooked", 90), ("sweet potato", 215), ("broccoli", 100), ("olive oil", 5)],
    "Pre-Workout": [("rice cakes lightly salted", 27), ("greek yogurt plain nonfat", 210), ("banana raw", 100), ("honey", 15)],
"Intra-Workout": [{"name": "Dextrose", "protein": 0, "calories": 183, "carbs": 50, "fat": 0, "fibre": 0}],    "Meal 3": [("salmon canned sockeye", 80), ("brown rice cooked", 210), ("black beans canned drained", 80), ("carrots", 100)],
    "Meal 4": [("almond milk unsweetened", 450), ("kiwi", 250), ("rolled oats dry", 30), ("chia seeds", 7), ("honey", 15)],
}

rest_day = {
    "Meal 1": [("almond milk unsweetened", 300), ("greek yogurt plain nonfat", 100), ("mixed berries", 150), ("honey", 10), ("egg raw", 112), ("sourdough bread", 50), ("red bell pepper raw", 150), ("kimchi", 70)],
    "Meal 2": [("chicken thigh", 80), ("spinach", 100), ("brown rice cooked", 180), ("sweet potato", 300), ("broccoli", 200), ("olive oil", 5)],
    "Meal 3": [("salmon canned sockeye", 120), ("brown rice cooked", 390), ("black beans canned drained", 80), ("carrots", 100)],
    "Meal 4": [("almond milk unsweetened", 450), ("kiwi", 250), ("rolled oats dry", 30), ("chia seeds", 7), ("honey", 15)],
}

print_day(training_day, "Training Day", "131.7g protein, 2612 calories, 417.2g carbs, 52.1g fat, 50.3g fibre", 408, 50)
print_day(rest_day, "Rest Day", "134.4g protein, 2601 calories, 398.7g carbs, 56.9g fat, 57.4g fibre", 385, 60)
