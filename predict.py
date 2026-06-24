import os
import random
import json

DB_PATH = os.path.join(os.path.dirname(__file__), 'model', 'nutrition_db.json')
NUTRITION_DB = {}

if os.path.exists(DB_PATH):
    with open(DB_PATH, 'r') as f:
        NUTRITION_DB = json.load(f)
else:
    NUTRITION_DB = {
        'Apple': {'Calories': '52 kcal', 'Protein': '0.3 g', 'Carbs': '14 g', 'Fat': '0.2 g', 'Fiber': '2.4 g'}
    }

FOOD_CLASSES = list(NUTRITION_DB.keys())

def predict_image(image_path):
    """
    Mock prediction logic using actual classes from the dataset.
    """
    predicted_class = random.choice(FOOD_CLASSES) if FOOD_CLASSES else 'Apple'
    confidence = round(random.uniform(85.0, 99.9), 1)
    
    return predicted_class, f"{confidence}%"

def get_nutrition_info(food_class):
    return NUTRITION_DB.get(food_class, {'Calories': 'N/A', 'Protein': 'N/A', 'Carbs': 'N/A', 'Fat': 'N/A', 'Fiber': 'N/A'})
