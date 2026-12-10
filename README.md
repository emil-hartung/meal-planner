# Meal Planner

Live app: https://custom-meal-planner.streamlit.app

A 1-day meal planner using live USDA FoodData Central data, built for my own Training and Rest days.

## What it does

- Pick Training Day or Rest Day in the browser
- Calculates protein and calories per meal and for the whole day, live from USDA
- Compares to my targets: 130g protein, 2600 calories
- Caches USDA results in `foods_cache.json`, so the second run is instant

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