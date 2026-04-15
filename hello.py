print("🥗 Diet & Nutrition Chatbot")
print("Type 'exit' to quit\n")

def calculate_calories(weight, goal):
    if goal == "weight loss":
        return weight * 25
    elif goal == "weight gain":
        return weight * 35
    else:
        return weight * 30

def protein_intake(weight):
    return weight * 1.5

while True:
    user = input("You: ").lower()

    if user == "exit":
        print("Chatbot: Stay healthy! 👋")
        break

    elif "diet" in user or "plan" in user:
        goal = input("Enter your goal (weight loss / weight gain / maintain): ").lower()
        weight = float(input("Enter your weight (kg): "))

        calories = calculate_calories(weight, goal)
        protein = protein_intake(weight)

        print("\n📊 Your Daily Plan:")
        print(f"Calories needed: {calories} kcal")
        print(f"Protein needed: {protein} g")

        if goal == "weight loss":
            print("\n🥗 Diet Suggestion:")
            print("- Eat more vegetables, fruits")
            print("- Avoid junk food")
            print("- Drink more water")

        elif goal == "weight gain":
            print("\n🍗 Diet Suggestion:")
            print("- Eat high-calorie foods (rice, nuts, milk)")
            print("- Increase protein intake")
            print("- Eat 5-6 meals per day")

        else:
            print("\n🍽️ Balanced Diet:")
            print("- Eat balanced meals")
            print("- Maintain protein, carbs, fats")

    elif "protein" in user:
        weight = float(input("Enter your weight (kg): "))
        print(f"Chatbot: You need approx {protein_intake(weight)} g protein daily 💪")

    else:
        print("Chatbot: Ask me about diet plan &  protein plan!")
        