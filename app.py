import streamlit as st
import joblib
import os
from recipe_generator import generate_recipe

def load_model(model_path):
    """Loads a pickled model from the specified path."""
    if os.path.exists(model_path):
        return joblib.load(model_path)
    return None

# --- App Configuration ---
st.set_page_config(
    page_title="Recipe AI",
    page_icon="🍲",
    layout="centered",
    initial_sidebar_state="auto",
)

# --- Load Models ---
MODEL_DIR = "models"
cuisine_model = load_model(os.path.join(MODEL_DIR, 'cuisine_model.pkl'))
meal_type_model = load_model(os.path.join(MODEL_DIR, 'meal_type_model.pkl'))
category_model = load_model(os.path.join(MODEL_DIR, 'category_model.pkl'))

# --- UI Layout ---
st.title("🍲 Recipe AI: Your Personal Chef")
st.markdown("Enter the ingredients you have, and I'll predict the dish type and generate a recipe for you!")

if not all([cuisine_model, meal_type_model, category_model]):
    st.error(
        "Models not found. Please run `train_model.py` to train and save the models first."
    )
    st.stop()


# --- User Input ---
st.header("Enter Your Ingredients")
ingredients_input = st.text_input(
    "List your ingredients, separated by commas (e.g., chicken, rice, tomato)",
    "pasta, tomato, cheese, basil"
)

if st.button("Generate Recipe", type="primary"):
    if ingredients_input:
        # Clean and process input
        user_ingredients = [ing.strip().lower() for ing in ingredients_input.split(',')]
        ingredients_str = " ".join(user_ingredients)

        # --- Prediction ---
        predicted_cuisine = cuisine_model.predict([ingredients_str])[0]
        predicted_meal_type = meal_type_model.predict([ingredients_str])[0]
        predicted_category = category_model.predict([ingredients_str])[0]

        # --- Display Results ---
        st.header("AI-Generated Recipe Suggestion")
        
        with st.spinner("Crafting your unique recipe..."):
            # Generate and display the recipe
            recipe = generate_recipe(user_ingredients, predicted_cuisine, predicted_meal_type, predicted_category)
            st.markdown(recipe)
    else:
        st.warning("Please enter at least one ingredient.")