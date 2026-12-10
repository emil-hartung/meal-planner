import streamlit as st
from usda import search_food
from meals import meal_totals

st.title("Meal Planner")
st.write("Live USDA totals for your Training and Rest days.")

training_day = {
    "Meal 1": [("almond milk unsweetened", 300), ("greek yogurt plain nonfat", 100), ("mixed berries", 150), ("honey", 10), ("egg raw", 112), ("sourdough bread", 50), ("red bell pepper raw", 150), ("kimchi", 70)],
    "Meal 2": [("chicken thigh", 60), ("spinach", 100), ("brown rice cooked", 90), ("sweet potato", 215), ("broccoli", 100), ("olive oil", 5)],
    "Pre-Workout": [("rice cakes lightly salted", 27), ("greek yogurt plain nonfat", 210), ("banana raw", 100), ("honey", 15)],
    "Intra-Workout": [{"name": "Dextrose", "protein": 0, "calories": 183}],
    "Meal 3": [("salmon canned sockeye", 80), ("brown rice cooked", 210), ("black beans canned drained", 80), ("carrots", 100)],
    "Meal 4": [("almond milk unsweetened", 450), ("kiwi", 250), ("oats rolled", 30), ("chia seeds", 7), ("honey", 15)],
}

rest_day = {
    "Meal 1": [("almond milk unsweetened", 300), ("greek yogurt plain nonfat", 100), ("mixed berries", 150), ("honey", 10), ("egg raw", 112), ("sourdough bread", 50), ("red bell pepper raw", 150), ("kimchi", 70)],
    "Meal 2": [("chicken thigh", 80), ("spinach", 100), ("brown rice cooked", 180), ("sweet potato", 300), ("broccoli", 200), ("olive oil", 5)],
    "Meal 3": [("salmon canned sockeye", 120), ("brown rice cooked", 390), ("black beans canned drained", 80), ("carrots", 100)],
    "Meal 4": [("almond milk unsweetened", 450), ("kiwi", 250), ("oats rolled", 30), ("chia seeds", 7), ("honey", 15)],
}

day_type = st.selectbox("Choose a day", ["Training Day", "Rest Day"])
day = training_day if day_type == "Training Day" else rest_day

if st.button("Calculate day"):
    with st.spinner("Calculating from USDA..."):
        day_protein = 0
        day_calories = 0
        for name, items in day.items():
            foods = [item if isinstance(item, dict) else search_food(item[0], item[1]) for item in items]
            protein, calories = meal_totals(foods)
            st.subheader(name)
            for food in foods:
                st.write(f"- {food['name']} - {food['protein']:.1f}g protein, {food['calories']:.1f} kcal")
            st.write(f"**{name} total: {protein:.1f}g protein, {calories:.1f} kcal**")
            day_protein += protein
            day_calories += calories

        st.subheader(f"Day total: {day_protein:.1f}g protein, {day_calories:.1f} kcal")
        st.write("Target: 130g protein, 2600 calories")
        st.write("Protein")
        st.progress(min(day_protein / 130, 1.0))
        st.write("Calories")
        st.progress(min(day_calories / 2600, 1.0))
        if day_protein >= 130:
            st.success("Protein target hit")
        else:
            st.write(f"Need {130 - day_protein:.1f}g more protein")
            