import pandas as pd
import json
import glob
import os

def build_nutrition_db():
    dataset_path = 'dataset'
    csv_files = glob.glob(os.path.join(dataset_path, 'FOOD-DATA-GROUP*.csv'))
    
    nutrition_db = {}
    
    for file in csv_files:
        try:
            df = pd.read_csv(file)
            
            for index, row in df.iterrows():
                food_name = str(row.get('food', '')).strip()
                if not food_name or food_name.lower() == 'nan':
                    continue
                
                # Format to a standardized dictionary
                nutrition_db[food_name] = {
                    'Calories': f"{row.get('Caloric Value', 'N/A')} kcal",
                    'Protein': f"{row.get('Protein', 'N/A')} g",
                    'Carbs': f"{row.get('Carbohydrates', 'N/A')} g",
                    'Fat': f"{row.get('Fat', 'N/A')} g",
                    'Fiber': f"{row.get('Dietary Fiber', 'N/A')} g"
                }
        except Exception as e:
            print(f"Error processing {file}: {e}")
            
    # Write to JSON in the model directory
    os.makedirs('model', exist_ok=True)
    out_path = 'model/nutrition_db.json'
    with open(out_path, 'w') as f:
        json.dump(nutrition_db, f, indent=4)
        
    print(f"Successfully built nutrition database with {len(nutrition_db)} food items.")

if __name__ == "__main__":
    build_nutrition_db()
