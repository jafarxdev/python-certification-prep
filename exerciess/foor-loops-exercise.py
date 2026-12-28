quantities = [500, 400, 15, 20, 30, 5]

print(quantities[5] < 10)

# for each value in sequence, perform this action

# syntax:
# for value in sequence:
# action

# example1:

# ingredient list
ingredients = ["pasta", "tomatoes", "garlic", "basil", "olive oil", "salt"]

# Loop through and print each ingredient
i = 1
for ingredient in ingredients:
    # print("Number " + str(i) + ": " + ingredient)
    print(f"Number {i}: {ingredient}")
    i+=1

#Learn and practice enumerate(). It is a useful built-in function for professional Python development.
print("Using enumerate() — Recommended")

for i, ingredient in enumerate(ingredients, start=1):
    print(f"Number {i}: {ingredient}")

#Looping through strings
ingredient_name = "pasta"
print(ingredient_name)
for letter in ingredient_name:
    print(letter)

#Looping through dictionaries
ingredients = {"pasta": 500, "tomatoes":400, "garlic":30}
#loop through keys and values
for item, qty in ingredients.items():
    print(item, ":", qty, "grams")