def generate_recipe(ingredients: list, cuisine: str, meal_type: str, category: str) -> str:
    """
    Generates a detailed, step-by-step recipe based on predicted classes and ingredients.

    Args:
        ingredients: A list of user-provided ingredients.
        cuisine: The predicted cuisine.
        meal_type: The predicted meal type.
        category: The predicted food category.

    Returns:
        A string containing a formatted, step-by-step recipe.
    """
    
    recipe_title = f"A Delicious {cuisine} {meal_type} ({category})"
    
    # Identify a primary ingredient to feature in the instructions
    main_ingredient = ingredients[0] if ingredients else "main ingredients"
    
    # Basic instructions based on cuisine
    instructions_map = {
        "Italian": [
            "Heat olive oil in a pan over medium heat.",
            f"Sauté aromatics like garlic, then add the {main_ingredient} and tomatoes.",
            "Cook until the ingredients are tender and the sauce has thickened.",
            "Season with basil, oregano, salt, and pepper.",
            "Serve hot, garnished with cheese if desired."
        ],
        "Indian": [
            "Heat oil or ghee in a pan and add cumin and mustard seeds.",
            "Once they splutter, add ginger, garlic, and onions. Sauté until golden brown.",
            "Add turmeric, chili powder, and other spices. Cook for a minute.",
            f"Add the {main_ingredient} and a little water. Cover and cook until tender.",
            "Garnish with fresh cilantro and serve with rice or bread."
        ],
        "Chinese": [
            "Heat oil in a wok or large skillet over high heat.",
            "Add garlic and ginger, stir-fry for 30 seconds until fragrant.",
            f"Add the {main_ingredient} and other ingredients, stir-frying quickly until cooked but still crisp.",
            "Add soy sauce, vinegar, and a pinch of sugar. Toss to combine.",
            "Serve immediately, garnished with spring onions."
        ],
        "Continental": [
            "Preheat your oven or heat a pan with butter or oil.",
            f"Season the {main_ingredient} with salt and pepper.",
            f"Cook the {main_ingredient} until golden brown and cooked through.",
            "If using cream or cheese, add it towards the end of cooking.",
            "Serve on a warm plate."
        ]
    }

    instructions = instructions_map.get(cuisine, instructions_map["Continental"])
    
    recipe = f"""
### {recipe_title}

**Cuisine:** {cuisine} | **Meal Type:** {meal_type} | **Category:** {category}

#### Ingredients:
- {', '.join(ingredients).title()}
- Plus standard kitchen staples like oil, salt, and pepper.

#### Preparation Method:
1.  **Prep:** Wash and chop all your ingredients as needed. Keep them ready.

#### Cooking Instructions:
"""
    for i, step in enumerate(instructions, 1):
        recipe += f"{i}.  {step}\n"
        
    recipe += "\n**Enjoy your meal!**"
    
    return recipe