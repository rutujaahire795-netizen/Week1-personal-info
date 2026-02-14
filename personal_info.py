"""
Personal Information Manager
Author: Rutuja Ahire
Description: A program that stores and displays personal information
             using variables, input/output, and string formatting.
"""
# Step 1: Welcome message
print("=" * 50)
print("       PERSONAL INFORMATION MANAGER")
print("=" * 50)
print()
# Step 2: Store static information with comments
name = "Rutuja Ahire"
age = 21
city = "Malegaon"
hobby = "Painting"
print("✓ Static information loaded successfully")
print()
# Step 3: Get user input with basic validation
print("Please provide some additional information:")
print("-" * 40)
while True:
    favorite_food = input("What's your favorite food? ").strip()
    
    if favorite_food == "":
        print("⚠️  Please enter a value for favorite food.")
    else:
        favorite_food = favorite_food.capitalize()
        break
while True:
    favorite_color = input("What's your favorite color? ").strip()
    
    if favorite_color == "":
        print("⚠️  Please enter a value for favorite color.")
    else:
        favorite_color = favorite_color.capitalize()
        break
print()
print("✓ User input received successfully")
print()
# Step 4: Display information in a formatted way
print("=" * 50)
print("            PERSONAL INFORMATION")
print("=" * 50)
print()
print("📋 BASIC INFORMATION")
print("-" * 30)
print(f"Name:    {name}")
print(f"Age:     {age} years")
print(f"City:    {city}")
print(f"Hobby:   {hobby.title()}") 
print()
print("🎨 PREFERENCES")
print("-" * 30)
print(f"Favorite Food:  {favorite_food}")
print(f"Favorite Color: {favorite_color}")
print()
# Step 6: Add enhancements
print("📊 ADDITIONAL INFORMATION")
print("-" * 30)
age_in_months = age * 12
print(f"Age in Months:  {age_in_months} months")
print(f"Initials:       {name[0]}.{name[name.find(' ') + 1]}.")
print(f"City Upper:     {city.upper()}")  
print()
# Step 5: Goodbye message
print("=" * 50)
print("Thank you for using the Personal Information Manager!")
print("=" * 50)