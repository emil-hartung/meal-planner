# Meal Planner

Live app: https://custom-meal-planner.streamlit.app

A 1-day meal planner using live USDA FoodData Central data, built for my own Training and Rest days.

## What it does

- Set calorie (1800–3500) and protein (80–200g) targets with sliders
- Generates a 1-day plan from 100 foods stored in SQLite (`foods.db`), built from USDA FoodData Central
- Shows per-meal and daily totals for calories, protein, carbs, fat, and fibre vs. targets
- Produces a grocery list totalling grams per food
- Also includes my own Training/Rest day plans, validated against Cronometer (within 27 kcal)

## Accuracy

Against my Cronometer plan:

- Training Day: 128.5g / 2587 kcal, vs Cronometer 131.7g / 2612 kcal
- Rest Day: 128.0g / 2574 kcal, vs Cronometer 134.4g / 2601 kcal

Both days within 27 kcal.

## Run it

1. Get a free USDA FoodData Central API key at https://api.data.gov/signup/
2. Create a `.env` file with `USDA_API_KEY=your_key_here`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `python -m streamlit run app.py`

Or run the terminal version: `python day.py`