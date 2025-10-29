#Name= Nicky rathee
#date=9/10/2025
#project title= calorie tracker app

print("welcome to calorie tracker app")
meals=[]
calories=[]
n=int(input("enter number of meals"))



for i in range(n):
    meal_name=input(f"enter the meal {i+1} Name:\n")
    calorie_amnt=float(input(f" enter the calorie of {meal_name}:\n"))
    meals.append(meal_name)
    calories.append(calorie_amnt)
    total_calories=float(sum(calories))


print("\nMeal Name\tcalories\n")
for i in range(n):
    print(f"{meals[i]}\t\t {calories[i]}")
print("\nTotal Calories Intake\t\t:",total_calories)
avg=(total_calories/n)
print("Average of Day:",avg)

limit=float(input("enter your daily calories limit:\n"))


if total_calories>limit:
    print("WARNING! COUNT YOUR CALORIES!!")
else:
    print("SUCCESS: WITHIN THE LIMIT")