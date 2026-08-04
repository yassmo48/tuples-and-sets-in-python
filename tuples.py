pasta= ("pasta", "Italian", 20, "Medium")
biryani= ("Chicken biryani", "Indian", 45, "Hard")
print("recipe 1:", pasta)
print("Name:", pasta[0])
print("Cuisine:", pasta[1])
print("Difficulty:", pasta[-1])

all_recipes = (pasta,biryani)
print("First recipe's cuisine:", all_recipes[0][1])
print("second recipe's difficulty:", all_recipes[1][-1])
print("Pasta's details (sliced)",pasta[1:3])

print("Pasta recipe details")
for detail in pasta:
    print(" -" , detail)

pasta_ingredients = {"garlic", "olive oil", "tomato", "chilli", "pasta", "garlic"}
biryani_ingredients = {"rice", "chicken", "garlic", "tomato", "onion", "spices"}

print("pasta ingredients", pasta_ingredients)
print("Biryani ingredients", biryani_ingredients)
print("total ingredients", len(pasta_ingredients))

pasta_ingredients.add("parmesean")
pasta_ingredients.discard("chilli")
print("updated pasta ingredients", pasta_ingredients)


all_ingredients=pasta_ingredients.union(biryani_ingredients)
common= pasta_ingredients.intersection(biryani_ingredients)
only_pasta= pasta_ingredients.difference(biryani_ingredients)
only_biryani= biryani_ingredients.difference(pasta_ingredients)
unique_to_each= pasta_ingredients.symmetric_difference(biryani_ingredients)

print("All ingredients (union)", all_ingredients)
print("common ingredients (intersection)",common )
print("only in pasta (difference)", only_pasta)
print("only in biryani (difference)", only_biryani)
print("unique to each (symmetric differnce)", unique_to_each)








