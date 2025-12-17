import pandas as pd
import random
import os

def generate_recipe_dataset(num_rows: int, output_path: str):
    """
    Generates a synthetic recipe dataset and saves it as a CSV file.

    Args:
        num_rows: The number of recipe entries to generate.
        output_path: The file path to save the CSV file.
    """
    # Define more structured data pools with logical associations
    data_pool = {
        "Indian": {
            "Meals": ["rice", "dal", "paneer", "chicken", "lamb", "fish", "naan"],
            "Snacks": ["samosa", "pakora", "chaat", "bhel"],
            "base": ["cumin", "turmeric", "chili", "ginger", "garlic", "curd", "mustard"]
        },
        "Italian": {
            "Meals": ["pasta", "risotto", "pizza", "chicken", "beef"],
            "Dessert": ["tiramisu", "panna cotta", "gelato"],
            "base": ["cheese", "tomato", "olive oil", "basil", "oregano", "garlic", "mushroom"]
        },
        "Chinese": {
            "Meals": ["noodles", "rice", "chicken", "pork", "beef", "tofu"],
            "Fast Food": ["dumplings", "spring roll", "fried rice"],
            "base": ["soy sauce", "ginger", "garlic", "spring onion", "vinegar", "chili sauce"]
        },
        "Continental": {
            "Breakfast": ["egg", "bacon", "sausage", "pancake", "waffle"],
            "Meals": ["steak", "roast chicken", "salmon", "potato"],
            "base": ["bread", "butter", "cheese", "milk", "cream", "pepper"]
        }
    }

    data = []
    for _ in range(num_rows):
        cuisine = random.choice(list(data_pool.keys()))
        
        # Choose a logical category for the cuisine
        possible_categories = [cat for cat in data_pool[cuisine] if cat != 'base']
        category = random.choice(possible_categories)
        
        # Combine base ingredients with category-specific ingredients
        base_ingredients = random.sample(data_pool[cuisine]['base'], k=random.randint(2, 3))
        specific_ingredients = random.sample(data_pool[cuisine][category], k=random.randint(1, 2))
        ingredients = " ".join(base_ingredients + specific_ingredients)
        
        data.append({
            "ingredients": ingredients,
            "meal_type": "Breakfast" if category == "Breakfast" else random.choice(["Lunch", "Dinner"]),
            "cuisine": cuisine,
            "category": category
        })

    df = pd.DataFrame(data)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Successfully generated dataset with {num_rows} rows at '{output_path}'")

if __name__ == "__main__":
    DATASET_PATH = "dataset/recipe_dataset_200.csv"
    generate_recipe_dataset(num_rows=200, output_path=DATASET_PATH)