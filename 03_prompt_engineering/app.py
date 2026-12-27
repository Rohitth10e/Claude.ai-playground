'''
Goal to write a prompt to generate a diet based on the user's preferences and dietary restrictions. The prompt should ask for the user's age, gender, weight, height, activity level, dietary restrictions (e.g., vegetarian, vegan, gluten-free), and any specific food preferences or dislikes. The output should be a detailed meal plan for one week, including breakfast, lunch, dinner, and snacks for each day. The meal plan should also include portion sizes and nutritional information (calories, protein, carbs, fats) for each meal.

sample inputs:
height, weight, age, gender, activity level, dietary restrictions, food preferences, dislikes
'''

'''
1. Set a Goal: Write a prompt to generate a diet based on the user's preferences and dietary restrictions.
2. Write an initial prompt
3. Evaluate the prompt using a test case
4. Apply prompt engineering techniques to improve the prompt based on the evaluation results
5. Re-evaluate the prompt using the same test case
'''

def run_prompt(prompt_inputs):
    prompt = f"""
What should this person eat?

- Height: {prompt_inputs["height"]}
- Weight: {prompt_inputs["weight"]}
- Goal: {prompt_inputs["goal"]}
- Dietary restrictions: {prompt_inputs["restrictions"]}
"""
    
    messages = []
    add_user_message(messages, prompt)
    return chat(messages)

results = evaluator.run_evaluation(
    run_prompt_function=run_prompt,
    dataset_file="dataset.json",
    extra_criteria="""
The output should include:
- Daily caloric total
- Macronutrient breakdown  
- Meals with exact foods, portions, and timing
"""
)

'''
Be clear, Be direct

2 types of Guidelines for prompt engineering:
1. on how the output should be structured or is expected
2. provide steps the model should follow to generate the output

Provide structure using XML tags:
Example:- Here are the last 20 Pages of our sales record: <sales_records> {sales_record} </sales_record>

Debug my code:

<my_code>
    printf('Hello)
</my_code>

Provide examples:

1. One-shot
2. Multi-shot
'''