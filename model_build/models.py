from pydantic import BaseModel


class Ingredient(BaseModel):
    name: str
    quantity: str
    
class Step(BaseModel):
    step_number: int
    description: str
    time_required: int


class NutritionInfo(BaseModel):
    calories: int
    carbohydrates: int
    protein: int
    fat: int
    sugar: int
    fiber: int
    cholesterol: int
    sodium: int
    vitamin_a_percent: int
    vitamin_c_percent: int
    calcium_percent: int
    iron_percent: int
    

class Recipe(BaseModel):
    id: str
    name: str
    cuisine: str
    ingredients: list[Ingredient]
    steps: list[Step]
    time_required: int
    nutrition_info: NutritionInfo
    method: str
    is_vegetarian: bool
    difficulty: str
    
    def __str__(self):
        return f"Recipe(id={self.id}, name='{self.name}', cuisine='{self.cuisine}', time_required='{self.time_required}', method='{self.method}', is_vegetarian={self.is_vegetarian}, difficulty='{self.difficulty}', ingredients=[{', '.join([ingredient.name for ingredient in self.ingredients])}], nutrition_info={self.nutrition_info})"