"""
Land measurement and soil analysis utilities
"""

import math
import numpy as np
from datetime import datetime, timedelta

class LandMeasurementSystem:
    """Handles land measurement calculations and soil analysis"""
    
    def __init__(self):
        # Conversion factors
        self.conversions = {
            'hectare': {
                'acre': 2.47105,
                'sq_meter': 10000,
                'sq_feet': 107639.1,
                'bigha': 3.95369,
                'gunta': 100
            },
            'acre': {
                'hectare': 0.404686,
                'sq_meter': 4046.86,
                'sq_feet': 43560,
                'bigha': 1.6,
                'gunta': 40.4686
            }
        }
        
        # Soil health scoring weights
        self.soil_weights = {
            'ph': 0.25,
            'nitrogen': 0.20,
            'phosphorus': 0.15,
            'potassium': 0.15,
            'organic_matter': 0.15,
            'moisture': 0.10
        }
        
        # Optimal ranges for soil parameters
        self.optimal_ranges = {
            'ph': {'min': 6.0, 'max': 7.5, 'optimal': 6.8},
            'nitrogen': {'min': 50, 'max': 150, 'optimal': 100},
            'phosphorus': {'min': 30, 'max': 80, 'optimal': 50},
            'potassium': {'min': 100, 'max': 200, 'optimal': 150},
            'organic_matter': {'min': 2.0, 'max': 3.5, 'optimal': 2.8},
            'moisture': {'min': 20, 'max': 40, 'optimal': 30}
        }
        
        # Crop water requirements (mm/day)
        self.crop_water_needs = {
            'Rice': 8.0,
            'Wheat': 5.0,
            'Maize': 7.0,
            'Cotton': 8.0,
            'Sugarcane': 10.0,
            'Soybean': 6.0,
            'Tomato': 6.5,
            'Potato': 5.5,
            'Barley': 4.5,
            'Groundnut': 5.0
        }
    
    def calculate_area(self, coordinates):
        """
        Calculate area from GPS coordinates using Shoelace formula
        coordinates: list of [lat, lng] pairs
        """
        if len(coordinates) < 3:
            raise ValueError("At least 3 coordinates required")
        
        # Convert to Earth coordinates (approximate)
        # This is simplified - for production use proper geodesic calculations
        area = 0
        n = len(coordinates)
        
        for i in range(n):
            j = (i + 1) % n
            area += coordinates[i][0] * coordinates[j][1]
            area -= coordinates[j][0] * coordinates[i][1]
        
        area = abs(area) / 2
        
        # Convert from degree^2 to square meters (approximate)
        # 1 degree latitude ≈ 111 km, 1 degree longitude varies with latitude
        avg_lat = sum(coord[0] for coord in coordinates) / n
        meters_per_degree_lat = 111000
        meters_per_degree_lng = 111000 * math.cos(math.radians(avg_lat))
        
        area_sq_meters = area * meters_per_degree_lat * meters_per_degree_lng
        
        return {
            'area_sq_meters': area_sq_meters,
            'area_hectares': area_sq_meters / 10000,
            'area_acres': area_sq_meters / 4046.86,
            'shape': self._detect_shape(coordinates)
        }
    
    def _detect_shape(self, coordinates):
        """Detect shape type from coordinates"""
        n = len(coordinates)
        
        if n == 3:
            return 'Triangle'
        elif n == 4:
            # Check if rectangle
            distances = []
            for i in range(4):
                j = (i + 1) % 4
                dist = self._distance(coordinates[i], coordinates[j])
                distances.append(dist)
            
            if abs(distances[0] - distances[2]) < 0.1 and abs(distances[1] - distances[3]) < 0.1:
                return 'Rectangle'
            else:
                return 'Quadrilateral'
        elif n > 4:
            # Check if polygon is regular-ish
            center = self._centroid(coordinates)
            distances = [self._distance(center, coord) for coord in coordinates]
            avg_dist = sum(distances) / n
            variance = sum((d - avg_dist) ** 2 for d in distances) / n
            
            if variance / avg_dist < 0.1:
                return f'Regular Polygon ({n} sides)'
            else:
                return f'Irregular Polygon ({n} sides)'
        
        return 'Polygon'
    
    def _distance(self, p1, p2):
        """Calculate distance between two points"""
        return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)
    
    def _centroid(self, coordinates):
        """Calculate centroid of polygon"""
        x = sum(coord[0] for coord in coordinates) / len(coordinates)
        y = sum(coord[1] for coord in coordinates) / len(coordinates)
        return (x, y)
    
    def soil_health_assessment(self, soil_data):
        """
        Assess soil health based on multiple parameters
        Returns score (0-100) and recommendations
        """
        score = 0
        recommendations = []
        details = {}
        
        for param, value in soil_data.items():
            if param in self.optimal_ranges:
                optimal = self.optimal_ranges[param]
                weight = self.soil_weights.get(param, 0.1)
                
                # Calculate parameter score
                if value < optimal['min']:
                    param_score = max(0, 100 * (value / optimal['min']))
                    recommendations.append(f"Increase {param}: Current {value} is below optimal range ({optimal['min']}-{optimal['max']})")
                elif value > optimal['max']:
                    param_score = max(0, 100 * (optimal['max'] / value))
                    recommendations.append(f"Decrease {param}: Current {value} is above optimal range ({optimal['min']}-{optimal['max']})")
                else:
                    # Within optimal range
                    if 'optimal' in optimal:
                        # Higher score closer to optimal value
                        distance = abs(value - optimal['optimal'])
                        range_width = optimal['max'] - optimal['min']
                        param_score = 100 * (1 - distance / (range_width / 2))
                    else:
                        # Uniform score within range
                        param_score = 100
                
                details[param] = {
                    'value': value,
                    'score': param_score,
                    'status': self._get_status(param_score),
                    'optimal_range': f"{optimal['min']}-{optimal['max']}"
                }
                
                score += param_score * weight
        
        # Overall assessment
        health_level = self._get_health_level(score)
        
        return {
            'overall_score': round(score, 1),
            'health_level': health_level,
            'details': details,
            'recommendations': recommendations,
            'fertilizer_recommendation': self._get_fertilizer_recommendation(soil_data)
        }
    
    def _get_status(self, score):
        """Get status based on score"""
        if score >= 80:
            return 'Excellent'
        elif score >= 60:
            return 'Good'
        elif score >= 40:
            return 'Fair'
        else:
            return 'Poor'
    
    def _get_health_level(self, score):
        """Get overall health level"""
        if score >= 80:
            return 'Excellent - Soil is in perfect condition'
        elif score >= 60:
            return 'Good - Soil needs minor improvements'
        elif score >= 40:
            return 'Fair - Soil needs significant improvements'
        else:
            return 'Poor - Soil requires immediate attention'
    
    def _get_fertilizer_recommendation(self, soil_data):
        """Generate fertilizer recommendations based on soil deficiencies"""
        recs = []
        
        # Nitrogen
        n = soil_data.get('nitrogen', 0)
        if n < 50:
            recs.append(f"Apply nitrogen fertilizer: {50 - n:.1f} kg/ha needed")
        
        # Phosphorus
        p = soil_data.get('phosphorus', 0)
        if p < 30:
            recs.append(f"Apply phosphorus fertilizer: {30 - p:.1f} kg/ha needed")
        
        # Potassium
        k = soil_data.get('potassium', 0)
        if k < 100:
            recs.append(f"Apply potassium fertilizer: {100 - k:.1f} kg/ha needed")
        
        # Organic matter
        om = soil_data.get('organic_matter', 0)
        if om < 2.0:
            recs.append(f"Add organic compost: {2.0 - om:.1f}% needed")
        
        if not recs:
            recs.append("No fertilizer needed - soil nutrients are adequate")
        
        return recs
    
    def irrigation_plan(self, area_hectares, crop_type, climate_data):
        """
        Generate irrigation plan based on crop and climate
        """
        if crop_type not in self.crop_water_needs:
            crop_type = 'Wheat'  # Default
        
        water_needs = self.crop_water_needs[crop_type]
        rainfall = climate_data.get('rainfall', 500)
        temperature = climate_data.get('temperature', 25)
        
        # Adjust water needs based on climate
        if temperature > 30:
            water_needs *= 1.2  # 20% more in hot weather
        elif temperature < 20:
            water_needs *= 0.8  # 20% less in cool weather
        
        # Subtract effective rainfall (assuming 70% efficiency)
        effective_rainfall = rainfall * 0.7 / 365  # Convert annual to daily
        irrigation_needed = max(0, water_needs - effective_rainfall)
        
        # Total water requirement
        daily_water_m3 = irrigation_needed * area_hectares * 10  # 1 mm = 10 m³/ha
        
        # Irrigation schedule
        if irrigation_needed > 0:
            schedule = f"Irrigate every {7 / irrigation_needed:.1f} days"
        else:
            schedule = "No irrigation needed - rainfall is sufficient"
        
        return {
            'crop_type': crop_type,
            'water_needs_mm_day': round(water_needs, 1),
            'irrigation_needed_mm_day': round(irrigation_needed, 1),
            'daily_water_m3': round(daily_water_m3, 1),
            'monthly_water_m3': round(daily_water_m3 * 30, 1),
            'irrigation_schedule': schedule,
            'recommended_method': self._get_irrigation_method(crop_type, area_hectares)
        }
    
    def _get_irrigation_method(self, crop_type, area_hectares):
        """Get recommended irrigation method"""
        if area_hectares < 0.5:
            return "Drip irrigation for water efficiency"
        elif area_hectares < 2:
            return "Sprinkler irrigation"
        elif area_hectares < 10:
            return "Furrow or border irrigation"
        else:
            return "Surface irrigation with proper management"
    
    def unit_conversion(self, value, from_unit, to_unit):
        """Convert between different area units"""
        if from_unit not in self.conversions or to_unit not in self.conversions[from_unit]:
            raise ValueError(f"Cannot convert from {from_unit} to {to_unit}")
        
        return value * self.conversions[from_unit][to_unit]