# quantities = [500, 400, 15, 20, 30, 5]
#
# print(quantities[5] < 10)

# for each value in sequence, perform this action

# syntax:
# for value in sequence:
# action

# example1:

# # ingredient list
# ingredients = ["pasta", "tomatoes", "garlic", "basil", "olive oil", "salt"]
#
# # Loop through and print each ingredient
# i = 1
# for ingredient in ingredients:
#     # print("Number " + str(i) + ": " + ingredient)
#     print(f"Number {i}: {ingredient}")
#     i+=1

# #Learn and practice enumerate(). It is a useful built-in function for professional Python development.
# print("Using enumerate() — Recommended")
#
# for i, ingredient in enumerate(ingredients, start=1):
#     print(f"Number {i}: {ingredient}")

# Looping through strings
# ingredient_name = "pasta"
# print(ingredient_name)
# for letter in ingredient_name:
#     print(letter)

# Looping through dictionaries
# ingredients = {"pasta": 500, "tomatoes":400, "garlic":30}
# #loop through keys and values
# for item, qty in ingredients.items():
#     print(item, ":", qty, "grams")

# #Exercise 1
# ingredients = ["fusilli", "tomatoes", "garlic", "basil", "olive oil", "salt"]
#
# # Loop through each ingredient in the list
# for item in ingredients:
#     print(item)
#
# # Iterate over the number of ingredients
# for item in range(1,7):
#     print("Adding ingredient", item)


# #Exercise 2
# quantities = [500, 400, 20, 15, 15, 7]
#
# # Loop through each quantity in the recipe
# for qty in quantities:
#     # Check if it's a large quantity (400g or more)
#     if qty >= 400:
#         print('Large quantity')
#     # Check if it's a medium quantity (200g or more)
#     elif qty >= 200:
#         print('Medium quantity')
#     # Otherwise it's a small quantity
#     else:
#         print('Small quantity')

# Exercise 3
recipe = {
    "fusilli": 500,
    "tomatoes": 400,
    "basil": 20,
    "garlic": 15,
    "olive oil": 15,
    "salt": 7
}

# Loop through the recipe dictionary items
for ingredient, qty in recipe.items():
    # Calculate the scaled quantity by multiplying by 2
    scaled_qty = qty * 2

    print(ingredient, ":", scaled_qty, "g")
