"""
Karnataka Crop Advisor - Provides district-specific crop recommendations
"""

import pandas as pd
import numpy as np
try:
    from datasets.karnataka_districts import KARNATAKA_DISTRICTS, SOIL_CHARACTERISTICS, CLIMATE_ZONES
except ImportError:
    # Fallback for direct execution
    import sys
    import os
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from datasets.karnataka_districts import KARNATAKA_DISTRICTS, SOIL_CHARACTERISTICS, CLIMATE_ZONES


class KarnatakaCropAdvisor:
    def __init__(self):
        self.districts = KARNATAKA_DISTRICTS
        self.soil_types = SOIL_CHARACTERISTICS
        self.climate_zones = CLIMATE_ZONES
        
    def get_district_info(self, district_name):
        """Get detailed information about a district"""
        if district_name in self.districts:
            return self.districts[district_name]
        return None
    
    def get_district_crops(self, district_name):
        """Get major crops for a district"""
        district = self.get_district_info(district_name)
        if district:
            return district['crops']
        return []
    
    def get_suitable_crops_by_soil(self, soil_type, current_ph):
        """Get crops suitable for specific soil type and pH"""
        suitable_crops = []
        if soil_type in self.soil_types:
            soil_info = self.soil_types[soil_type]
            ph_min, ph_max = soil_info['ph_range']
            
            # Check if current pH is within soil's optimal range
            if ph_min <= current_ph <= ph_max:
                suitable_crops = soil_info['suitable_for']
        
        return suitable_crops
    
    def predict_best_crops(self, district_name, soil_data=None):
        """
        Predict best crops for a district with optional soil data
        """
        district = self.get_district_info(district_name)
        if not district:
            return []
        
        # Default recommendations based on district
        recommendations = []
        
        for crop, info in district['major_crops'].items():
            score = self.calculate_crop_score(crop, district, soil_data)
            recommendations.append({
                'crop': crop,
                'season': info['season'],
                'area_percent': info['area_percent'],
                'score': score,
                'reasoning': self.get_crop_reasoning(crop, district)
            })
        
        # Sort by score
        recommendations.sort(key=lambda x: x['score'], reverse=True)
        return recommendations
    
    def calculate_crop_score(self, crop_name, district, soil_data=None):
        """
        Calculate suitability score for a crop (0-100)
        """
        score = 50  # Base score
        
        # Adjust based on district's major crops
        if crop_name in district['crops']:
            score += 20
        
        # Adjust based on area percentage
        if crop_name in district['major_crops']:
            score += district['major_crops'][crop_name]['area_percent'] * 0.3
        
        # Adjust based on soil data if provided
        if soil_data:
            score = self.adjust_score_for_soil(score, crop_name, soil_data)
        
        # Ensure score is within 0-100
        return min(100, max(0, score))
    
    def adjust_score_for_soil(self, base_score, crop_name, soil_data):
        """Adjust score based on soil parameters"""
        adjusted_score = base_score
        
        # pH adjustment
        ph = soil_data.get('ph', 7.0)
        if crop_name in ['Coffee', 'Tea', 'Rubber']:
            # Acid-loving crops
            if 4.5 <= ph <= 6.0:
                adjusted_score += 15
            else:
                adjusted_score -= 10
        elif crop_name in ['Cotton', 'Wheat', 'Sugarcane']:
            # Neutral to alkaline loving
            if 6.5 <= ph <= 8.0:
                adjusted_score += 15
            else:
                adjusted_score -= 10
        
        # Organic matter adjustment
        organic_matter = soil_data.get('organic_matter', 0)
        if organic_matter > 2.0:  # High organic matter
            if crop_name in ['Vegetables', 'Fruits', 'Flowers']:
                adjusted_score += 10
        
        return adjusted_score
    
    def get_crop_reasoning(self, crop_name, district):
        """Get reasoning for why crop is suitable"""
        reasoning = []
        
        if crop_name in district['crops']:
            reasoning.append(f"Traditionally grown in {district['soil_type']} soil")
        
        if crop_name in ['Coffee', 'Cardamom', 'Pepper']:
            reasoning.append("Suitable for hilly regions with high rainfall")
        elif crop_name in ['Coconut', 'Arecanut']:
            reasoning.append("Thrives in coastal and high rainfall areas")
        elif crop_name in ['Cotton', 'Groundnut', 'Sunflower']:
            reasoning.append("Suitable for dryland farming")
        
        return ", ".join(reasoning)
    
    def get_district_soil_parameters(self, district_name):
        """Get typical soil parameters for a district"""
        district = self.get_district_info(district_name)
        if not district:
            return None
        
        soil_type = district['soil_type']
        if soil_type in self.soil_types:
            ph_min, ph_max = self.soil_types[soil_type]['ph_range']
            avg_ph = (ph_min + ph_max) / 2
            
            return {
                'soil_type': soil_type,
                'typical_ph': round(avg_ph, 1),
                'ph_range': (ph_min, ph_max),
                'organic_matter': self.soil_types[soil_type]['organic_matter'],
                'water_holding': self.soil_types[soil_type]['water_holding']
            }
        
        return None
    
    def get_districts_by_zone(self, zone_name):
        """Get all districts in a climate zone"""
        if zone_name in self.climate_zones:
            return self.climate_zones[zone_name]
        return []
    
    def get_crop_zones(self, crop_name):
        """Find which zones are best for a particular crop"""
        zones = {}
        
        for zone, districts in self.climate_zones.items():
            crop_count = 0
            total_districts = len(districts)
            
            for district in districts:
                if district in self.districts:
                    if crop_name in self.districts[district]['crops']:
                        crop_count += 1
            
            if total_districts > 0:
                percentage = (crop_count / total_districts) * 100
                zones[zone] = round(percentage, 1)
        
        # Sort zones by percentage
        sorted_zones = dict(sorted(zones.items(), key=lambda x: x[1], reverse=True))
        return sorted_zones
    
    def generate_sample_data(self, district_name, num_samples=100):
        """Generate sample training data for a district"""
        samples = []
        district = self.get_district_info(district_name)
        
        if not district:
            return samples
        
        np.random.seed(42)
        
        for _ in range(num_samples):
            # Generate realistic values based on district characteristics
            sample = {
                'N': np.random.randint(50, 150),  # Nitrogen
                'P': np.random.randint(30, 100),   # Phosphorus
                'K': np.random.randint(40, 120),   # Potassium
                'temperature': district['avg_temperature'] + np.random.uniform(-3, 3),
                'humidity': np.random.randint(60, 90),
                'ph': np.random.uniform(5.5, 8.0),
                'rainfall': district['avg_rainfall'] + np.random.uniform(-100, 100),
                'district': district_name
            }
            
            # Assign crop based on generated parameters
            sample['crop_label'] = self.assign_crop_label(sample, district)
            samples.append(sample)
        
        return samples
    
    def assign_crop_label(self, sample, district):
        """Assign crop label based on parameters"""
        temp = sample['temperature']
        rainfall = sample['rainfall']
        ph = sample['ph']
        
        # Priority to district's major crops
        major_crops = list(district['major_crops'].keys())
        
        if temp < 22 and rainfall > 1500:
            return 'Coffee' if 'Coffee' in major_crops else major_crops[0]
        elif temp > 28 and rainfall < 800:
            return 'Cotton' if 'Cotton' in major_crops else major_crops[0]
        elif rainfall > 1000:
            return 'Paddy' if 'Paddy' in major_crops else major_crops[0]
        elif 6.0 <= ph <= 7.0:
            return 'Groundnut' if 'Groundnut' in major_crops else major_crops[0]
        else:
            return major_crops[0] if major_crops else 'Unknown'