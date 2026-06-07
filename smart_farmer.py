print("=== AI Smart Farmer App ===")

# Crop Recommendation
soil = input("Enter Soil Type (Loamy/Clay/Sandy): ")
season = input("Enter Season (Summer/Winter/Rainy): ")

if soil.lower() == "loamy" and season.lower() == "rainy":
    crop = "Rice"
elif soil.lower() == "clay" and season.lower() == "winter":
    crop = "Wheat"
elif soil.lower() == "sandy" and season.lower() == "summer":
    crop = "Groundnut"
else:
    crop = "Maize"

print("\nRecommended Crop:", crop)

# Disease Detection
print("\n=== Plant Disease Detection ===")

leaf_color = input("Enter Leaf Color (green/yellow/brown): ")

if leaf_color.lower() == "yellow":
    print("Disease: Nitrogen Deficiency")
elif leaf_color.lower() == "brown":
    print("Disease: Fungal Infection")
else:
    print("Plant Status: Healthy")

print("\nThank you for using AI Smart Farmer App!")
