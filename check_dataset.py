import pandas as pd

def analyze_dataset(file_path: str):
    """
    Loads a recipe dataset and prints a summary analysis.
    Args:
        file_path: The path to the CSV dataset file.
    """
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"Error: The file at '{file_path}' was not found.")
        return
    
    print("--- Dataset Analysis ---")
    
    print("First 5 rows:")
    print(df.head())
    
    print("\nDataset Info:")
    df.info()
    
    # Print distribution for categorical columns
    for column in ['cuisine', 'meal_type', 'category']:
        print(f"\n{column.replace('_', ' ').title()} distribution:")
        print(df[column].value_counts())
    
    print("\n--- End of Analysis ---")

if __name__ == "__main__":
    DATASET_PATH = "dataset/recipe_dataset_200.csv"
    analyze_dataset(DATASET_PATH)
