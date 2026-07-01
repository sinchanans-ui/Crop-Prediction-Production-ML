import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from utils.karnataka_advisor import KarnatakaCropAdvisor

advisor = KarnatakaCropAdvisor()

# Test with Bangalore Urban
print("Testing with Bangalore Urban district:")
district_info = advisor.get_district_info('Bangalore Urban')
print(f"Soil Type: {district_info['soil_type']}")
print(f"Avg Temperature: {district_info['avg_temperature']}°C")
print(f"Avg Rainfall: {district_info['avg_rainfall']}mm")

# Get recommendations
recommendations = advisor.predict_best_crops('Bangalore Urban')
print("\nTop 3 recommendations:")
for i, rec in enumerate(recommendations[:3], 1):
    print(f"{i}. {rec['crop']} - Score: {rec['score']}%")

# Test soil parameters
print("\nSoil parameters for Bangalore Urban:")
soil_params = advisor.get_district_soil_parameters('Bangalore Urban')
print(soil_params)