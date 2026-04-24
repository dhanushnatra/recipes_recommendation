import pandas as pd
from models import Step, NutritionInfo, Ingredient, Recipe

master = pd.read_csv('./dataset/recipes_master.csv')

nutrition = pd.read_csv('./dataset/recipe_nutrition.csv')

steps = pd.read_csv('./dataset/recipe_steps.csv')

ingredients = pd.read_csv('./dataset/recipe_ingredients.csv')


def get_steps_by_recipe_id(recipe_id: int)->list[Step]:
    steps_data = (steps[steps['recipe_id'] == recipe_id]).sort_values(by='step_number')
    return [Step(step_number=row['step_number'], description=row['step_description'], time_required=row['estimated_time_minutes']) for index, row in steps_data.iterrows()]

def get_ingredients_by_recipe_id(recipe_id: int)->list[Ingredient]:
    ingredients_data = (ingredients[ingredients['recipe_id'] == recipe_id]).sort_values(by='ingredient_number')
    return [Ingredient(name=row['ingredient_name'], quantity=row['quantity']) for index, row in ingredients_data.iterrows()]


def get_nutrition_info_by_recipe_id(recipe_id: int)->NutritionInfo:
    nutrition_data = nutrition[nutrition['recipe_id'] == recipe_id].iloc[0]
    return NutritionInfo(
        calories=nutrition_data['calories'],
        carbohydrates=nutrition_data['carbohydrates_g'],
        protein=nutrition_data['protein_g'],
        fat=nutrition_data['fat_g'],
        sugar=nutrition_data['sugar_g'],
        fiber=nutrition_data['fiber_g'],
        cholesterol=nutrition_data['cholesterol_mg'],
        sodium=nutrition_data['sodium_mg'],
        vitamin_a_percent=nutrition_data['vitamin_a_percent'],
        vitamin_c_percent=nutrition_data['vitamin_c_percent'],
        calcium_percent=nutrition_data['calcium_percent'],
        iron_percent=nutrition_data['iron_percent']
    )

    
def get_all_recipes()->list[Recipe]:
    recipes = []
    for index, row in master.iterrows():
        recipe_id = row['recipe_id']
        recipe = Recipe(
            id=recipe_id,
            name=row['recipe_name'],
            cuisine=row['cuisine'],
            ingredients=get_ingredients_by_recipe_id(recipe_id),
            steps=get_steps_by_recipe_id(recipe_id),
            time_required=row['total_time_minutes'],
            nutrition_info=get_nutrition_info_by_recipe_id(recipe_id),
            method=row['cooking_method'],
            is_vegetarian=row['is_vegetarian'],
            difficulty=row['difficulty']
        )
        recipes.append(recipe)
    return recipes


recipes:list[Recipe] = get_all_recipes()


del master
del nutrition
del steps
del ingredients


print(f"Total recipes loaded: {len(recipes)}")