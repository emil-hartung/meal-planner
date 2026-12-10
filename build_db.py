import sqlite3
from usda import search_food

conn = sqlite3.connect("foods.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS foods")
cursor.execute("""
CREATE TABLE foods (
    id INTEGER PRIMARY KEY,
    name TEXT,
    protein REAL,
    calories REAL,
    carbs REAL,
    fat REAL,
    fibre REAL
)
""")

foods_to_add = [
    "chicken breast",
    "chicken thigh",
    "salmon canned sockeye",
    "greek yogurt plain nonfat",
    "egg raw",
    "brown rice cooked",
    "sweet potato",
    "broccoli",
    "spinach",
    "black beans",
    "almond milk unsweetened",
    "rolled oats dry",
    "banana raw",
    "kiwi",
    "chia seeds",
    "honey",
    "sourdough bread",
    "kimchi",
    "carrots",
    "rice cakes lightly salted",
    "olive oil",
    "peanut butter",
    "ground beef",
    "pasta",
    "cottage cheese",
    "turkey breast",
    "cod",
    "tuna canned water",
    "tofu",
    "lentils cooked",
    "chickpeas",
    "quinoa cooked",
    "white rice cooked",
    "whole wheat bread",
    "milk whole",
    "cheddar cheese",
    "almonds",
    "walnuts",
    "avocado raw",
    "apple raw",
    "orange raw",
    "blueberries",
    "strawberries",
    "green beans",
    "zucchini",
    "cauliflower",
    "red bell pepper raw",
    "onion",
    "potato baked",
    "pork chop",
    "shrimp",
    "salmon fillet",
    "ground turkey",
    "lean beef steak",
    "tempeh",
    "edamame",
    "kidney beans",
    "corn",
    "peas",
    "asparagus",
    "mushrooms",
    "cucumber raw",
    "lettuce",
    "tomato raw",
    "grapes",
    "mango",
    "pineapple",
    "pear raw",
    "peach raw",
    "butter",
    "cream cheese",
    "hummus",
    "tortilla",
    "cereal",
    "granola",
    "ham",
    "bacon",
    "sausage",
    "chicken wings",
    "sardines",
    "crab",
    "lobster",
    "scallops",
    "soy milk unsweetened",
    "oat milk",
    "coconut milk",
    "almond butter",
    "cashews",
    "pistachios",
    "pumpkin seeds",
    "sunflower seeds",
    "flax seeds",
    "couscous cooked",
    "barley cooked",
    "brown bread",
    "pita bread",
    "crackers",
    "pretzels",
    "popcorn",
    "dark chocolate",
]

for query in foods_to_add:
    food = search_food(query, 100)
    cursor.execute(
        "INSERT INTO foods (name, protein, calories, carbs, fat, fibre) VALUES (?, ?, ?, ?, ?, ?)",
        (food["name"], food["protein"], food["calories"], food["carbs"], food["fat"], food["fibre"]),
    )
    print(f"Added {food['name']}")

conn.commit()
print("Total foods:", cursor.execute("SELECT COUNT(*) FROM foods").fetchone()[0])
print("High protein, low calorie:")
for row in cursor.execute("SELECT name, protein, calories FROM foods WHERE protein > 20 AND calories < 200 ORDER BY protein DESC"):
    print(row)

conn.close()
