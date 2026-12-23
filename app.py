import streamlit as st
from usda import search_food
from meals import meal_totals
from db import search_db
from generate import generate_day

st.title("Meal Planner")
st.write("Live USDA totals for your Training and Rest days.")
st.subheader("Search foods")
query = st.text_input("Food name")
if st.button("Search"):
    results = search_db(query)
    if results:
        for food in results:
            st.write(f"{food['name']} - {food['protein']:.1f}g protein, {food['calories']:.1f} kcal, {food['carbs']:.1f}g carbs, {food['fat']:.1f}g fat, {food['fibre']:.1f}g fibre (per 100g)")
    else:
        st.write("No foods found")

st.subheader("Generate a new day")
target_protein = st.slider("Target protein (g)", 80, 200, 130)
target_calories = st.slider("Target calories", 1800, 3500, 2600)
if st.button("Generate a day"):
    day, totals = generate_day(target_protein, target_calories)
    for name, foods in day.items():
        st.write(f"**{name}**")
        for food in foods:
            st.write(f"{food['name']} - {food['protein']:.1f}g protein, {food['calories']:.1f} kcal, {food['carbs']:.1f}g carbs, {food['fat']:.1f}g fat, {food['fibre']:.1f}g fibre")
        meal = meal_totals(foods)
        st.write(f"Meal total: {meal['protein']:.1f}g protein, {meal['calories']:.1f} kcal, {meal['carbs']:.1f}g carbs, {meal['fat']:.1f}g fat, {meal['fibre']:.1f}g fibre")
    st.subheader(f"Day total: {totals['protein']:.1f}g protein, {totals['calories']:.1f} kcal, {totals['carbs']:.1f}g carbs, {totals['fat']:.1f}g fat, {totals['fibre']:.1f}g fibre")
    st.write(f"Target: {target_protein}g protein, {target_calories} calories")
    if abs(totals['calories'] - target_calories) / target_calories > 0.05 or totals['protein'] < 0.95 * target_protein:
        st.warning("Couldn't hit both targets with the current foods — closest plan shown.")
    st.subheader("Grocery list")
    grocery = {}
    for foods in day.values():
        for food in foods:
            grocery[food["name"]] = grocery.get(food["name"], 0) + food["grams"]
    for name, grams in grocery.items():
        st.write(f"{name} - {grams:.0f}g")

training_day = {
    "Meal 1": [("almond milk unsweetened", 300), ("greek yogurt plain nonfat", 100), ("mixed berries", 150), ("honey", 10), ("egg raw", 112), ("sourdough bread", 50), ("red bell pepper raw", 150), ("kimchi", 70)],
    "Meal 2": [("chicken thigh", 60), ("spinach", 100), ("brown rice cooked", 90), ("sweet potato", 215), ("broccoli", 100), ("olive oil", 5)],
    "Pre-Workout": [("rice cakes lightly salted", 27), ("greek yogurt plain nonfat", 210), ("banana raw", 100), ("honey", 15)],
"Intra-Workout": [{"name": "Dextrose", "protein": 0, "calories": 183, "carbs": 50, "fat": 0, "fibre": 0}],    "Meal 3": [("salmon canned sockeye", 80), ("brown rice cooked", 210), ("black beans", 80), ("carrots", 100)],
    "Meal 4": [("almond milk unsweetened", 450), ("kiwi", 250), ("rolled oats dry", 30), ("chia seeds", 7), ("honey", 15)],
}

rest_day = {
    "Meal 1": [("almond milk unsweetened", 300), ("greek yogurt plain nonfat", 100), ("mixed berries", 150), ("honey", 10), ("egg raw", 112), ("sourdough bread", 50), ("red bell pepper raw", 150), ("kimchi", 70)],
    "Meal 2": [("chicken thigh", 80), ("spinach", 100), ("brown rice cooked", 180), ("sweet potato", 300), ("broccoli", 200), ("olive oil", 5)],
    "Meal 3": [("salmon canned sockeye", 120), ("brown rice cooked", 390), ("black beans", 80), ("carrots", 100)],
    "Meal 4": [("almond milk unsweetened", 450), ("kiwi", 250), ("rolled oats dry", 30), ("chia seeds", 7), ("honey", 15)],
}

day_type = st.selectbox("Choose a day", ["Training Day", "Rest Day"])
day = training_day if day_type == "Training Day" else rest_day

if st.button("Calculate day"):
    with st.spinner("Calculating from USDA..."):
        totals = {"protein": 0, "calories": 0, "carbs": 0, "fat": 0, "fibre": 0}
        for name, items in day.items():
            foods = [item if isinstance(item, dict) else search_food(item[0], item[1]) for item in items]
            meal = meal_totals(foods)
            st.subheader(name)
            for food in foods:
                st.write(f"- {food['name']} - {food['protein']:.1f}g protein, {food['calories']:.1f} kcal, {food.get('carbs', 0):.1f}g carbs, {food.get('fat', 0):.1f}g fat, {food.get('fibre', 0):.1f}g fibre")
            st.write(f"**{name} total: {meal['protein']:.1f}g protein, {meal['calories']:.1f} kcal, {meal['carbs']:.1f}g carbs, {meal['fat']:.1f}g fat, {meal['fibre']:.1f}g fibre**")
            for key in totals:
                totals[key] += meal[key]

        st.subheader(f"Day total: {totals['protein']:.1f}g protein, {totals['calories']:.1f} kcal, {totals['carbs']:.1f}g carbs, {totals['fat']:.1f}g fat, {totals['fibre']:.1f}g fibre")
        if day_type == "Training Day":
            st.write("Target: 130g protein, 2600 calories, 408g carbs, 50g fat, 50g fibre")
        else:
            st.write("Target: 130g protein, 2600 calories, 385g carbs, 60g fat, 50g fibre")
        st.write("Protein")
        st.progress(min(totals['protein'] / 130, 1.0))
        st.write("Calories")
        st.progress(min(totals['calories'] / 2600, 1.0))
        st.write("Carbs")
        st.progress(min(totals['carbs'] / (408 if day_type == "Training Day" else 385), 1.0))
        if totals['protein'] >= 130:
            st.success("Protein target hit")
        else:
            st.write(f"Need {130 - totals['protein']:.1f}g more protein")
