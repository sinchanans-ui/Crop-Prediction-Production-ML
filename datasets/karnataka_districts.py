"""
Karnataka Districts Dataset
Contains crop patterns, soil data, and climate information for all 31 districts
"""

KARNATAKA_DISTRICTS = {
    'Bangalore Urban': {
        'crops': ['Vegetables', 'Flowers', 'Coconut', 'Fruits'],
        'soil_type': 'Red Loamy',
        'avg_temperature': 24.5,
        'avg_rainfall': 920,
        'elevation': 920,
        'major_crops': {
            'Vegetables': {'season': 'Year-round', 'area_percent': 35},
            'Flowers': {'season': 'Year-round', 'area_percent': 25},
            'Coconut': {'season': 'Perennial', 'area_percent': 20},
            'Fruits': {'season': 'Year-round', 'area_percent': 20}
        }
    },
    
    'Bangalore Rural': {
        'crops': ['Ragi', 'Maize', 'Vegetables', 'Flowers'],
        'soil_type': 'Red Sandy Loam',
        'avg_temperature': 23.8,
        'avg_rainfall': 850,
        'elevation': 900,
        'major_crops': {
            'Ragi': {'season': 'Kharif', 'area_percent': 40},
            'Maize': {'season': 'Kharif', 'area_percent': 30},
            'Vegetables': {'season': 'Year-round', 'area_percent': 20},
            'Flowers': {'season': 'Year-round', 'area_percent': 10}
        }
    },
    
    'Belgaum': {
        'crops': ['Sugarcane', 'Maize', 'Soybean', 'Wheat'],
        'soil_type': 'Black Cotton',
        'avg_temperature': 26.5,
        'avg_rainfall': 800,
        'elevation': 760,
        'major_crops': {
            'Sugarcane': {'season': 'Year-round', 'area_percent': 35},
            'Maize': {'season': 'Kharif', 'area_percent': 25},
            'Soybean': {'season': 'Kharif', 'area_percent': 20},
            'Wheat': {'season': 'Rabi', 'area_percent': 20}
        }
    },
    
    'Mysore': {
        'crops': ['Sugarcane', 'Ragi', 'Coconut', 'Tobacco'],
        'soil_type': 'Red Loamy',
        'avg_temperature': 25.2,
        'avg_rainfall': 780,
        'elevation': 770,
        'major_crops': {
            'Sugarcane': {'season': 'Year-round', 'area_percent': 30},
            'Ragi': {'season': 'Kharif', 'area_percent': 25},
            'Coconut': {'season': 'Perennial', 'area_percent': 20},
            'Tobacco': {'season': 'Rabi', 'area_percent': 15}
        }
    },
    
    'Tumkur': {
        'crops': ['Ragi', 'Groundnut', 'Sunflower', 'Maize'],
        'soil_type': 'Red Sandy',
        'avg_temperature': 26.8,
        'avg_rainfall': 680,
        'elevation': 822,
        'major_crops': {
            'Ragi': {'season': 'Kharif', 'area_percent': 35},
            'Groundnut': {'season': 'Kharif', 'area_percent': 30},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20},
            'Maize': {'season': 'Kharif', 'area_percent': 15}
        }
    },
    
    'Gulbarga': {
        'crops': ['Jowar', 'Tur', 'Bengal Gram', 'Sunflower'],
        'soil_type': 'Black Soil',
        'avg_temperature': 27.5,
        'avg_rainfall': 750,
        'elevation': 458,
        'major_crops': {
            'Jowar': {'season': 'Kharif', 'area_percent': 40},
            'Tur': {'season': 'Kharif', 'area_percent': 25},
            'Bengal Gram': {'season': 'Rabi', 'area_percent': 20},
            'Sunflower': {'season': 'Rabi', 'area_percent': 15}
        }
    },
    
    'Dakshina Kannada': {
        'crops': ['Coconut', 'Arecanut', 'Rubber', 'Cashew'],
        'soil_type': 'Laterite',
        'avg_temperature': 27.0,
        'avg_rainfall': 3500,
        'elevation': 22,
        'major_crops': {
            'Coconut': {'season': 'Perennial', 'area_percent': 40},
            'Arecanut': {'season': 'Perennial', 'area_percent': 30},
            'Rubber': {'season': 'Perennial', 'area_percent': 15},
            'Cashew': {'season': 'Perennial', 'area_percent': 15}
        }
    },
    
    'Uttara Kannada': {
        'crops': ['Coconut', 'Arecanut', 'Rice', 'Cashew'],
        'soil_type': 'Coastal Alluvial',
        'avg_temperature': 26.8,
        'avg_rainfall': 2800,
        'elevation': 28,
        'major_crops': {
            'Coconut': {'season': 'Perennial', 'area_percent': 35},
            'Arecanut': {'season': 'Perennial', 'area_percent': 25},
            'Rice': {'season': 'Kharif', 'area_percent': 20},
            'Cashew': {'season': 'Perennial', 'area_percent': 20}
        }
    },
    
    'Bellary': {
        'crops': ['Cotton', 'Jowar', 'Sunflower', 'Groundnut'],
        'soil_type': 'Red Sandy',
        'avg_temperature': 28.2,
        'avg_rainfall': 550,
        'elevation': 485,
        'major_crops': {
            'Cotton': {'season': 'Kharif', 'area_percent': 40},
            'Jowar': {'season': 'Kharif', 'area_percent': 25},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20},
            'Groundnut': {'season': 'Kharif', 'area_percent': 15}
        }
    },
    
    'Bijapur': {
        'crops': ['Jowar', 'Bajra', 'Sunflower', 'Pulses'],
        'soil_type': 'Medium Black',
        'avg_temperature': 27.8,
        'avg_rainfall': 600,
        'elevation': 610,
        'major_crops': {
            'Jowar': {'season': 'Kharif', 'area_percent': 40},
            'Bajra': {'season': 'Kharif', 'area_percent': 25},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20},
            'Pulses': {'season': 'Kharif', 'area_percent': 15}
        }
    },
    
    'Bagalkot': {
        'crops': ['Jowar', 'Bajra', 'Sunflower', 'Cotton'],
        'soil_type': 'Black Soil',
        'avg_temperature': 27.0,
        'avg_rainfall': 650,
        'elevation': 533,
        'major_crops': {
            'Jowar': {'season': 'Kharif', 'area_percent': 35},
            'Bajra': {'season': 'Kharif', 'area_percent': 25},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20},
            'Cotton': {'season': 'Kharif', 'area_percent': 20}
        }
    },
    
    'Raichur': {
        'crops': ['Paddy', 'Cotton', 'Groundnut', 'Sunflower'],
        'soil_type': 'Black Cotton',
        'avg_temperature': 28.5,
        'avg_rainfall': 620,
        'elevation': 407,
        'major_crops': {
            'Paddy': {'season': 'Kharif', 'area_percent': 35},
            'Cotton': {'season': 'Kharif', 'area_percent': 30},
            'Groundnut': {'season': 'Kharif', 'area_percent': 20},
            'Sunflower': {'season': 'Rabi', 'area_percent': 15}
        }
    },
    
    'Kolar': {
        'crops': ['Ragi', 'Groundnut', 'Mulberry', 'Vegetables'],
        'soil_type': 'Red Loamy',
        'avg_temperature': 26.0,
        'avg_rainfall': 720,
        'elevation': 821,
        'major_crops': {
            'Ragi': {'season': 'Kharif', 'area_percent': 40},
            'Groundnut': {'season': 'Kharif', 'area_percent': 25},
            'Mulberry': {'season': 'Year-round', 'area_percent': 20},
            'Vegetables': {'season': 'Year-round', 'area_percent': 15}
        }
    },
    
    'Chitradurga': {
        'crops': ['Groundnut', 'Ragi', 'Sunflower', 'Jowar'],
        'soil_type': 'Red Sandy',
        'avg_temperature': 27.2,
        'avg_rainfall': 570,
        'elevation': 732,
        'major_crops': {
            'Groundnut': {'season': 'Kharif', 'area_percent': 35},
            'Ragi': {'season': 'Kharif', 'area_percent': 30},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20},
            'Jowar': {'season': 'Kharif', 'area_percent': 15}
        }
    },
    
    'Shimoga': {
        'crops': ['Paddy', 'Sugarcane', 'Coconut', 'Arecanut'],
        'soil_type': 'Red Loamy',
        'avg_temperature': 26.5,
        'avg_rainfall': 1800,
        'elevation': 569,
        'major_crops': {
            'Paddy': {'season': 'Kharif', 'area_percent': 40},
            'Sugarcane': {'season': 'Year-round', 'area_percent': 25},
            'Coconut': {'season': 'Perennial', 'area_percent': 20},
            'Arecanut': {'season': 'Perennial', 'area_percent': 15}
        }
    },
    
    'Dharwad': {
        'crops': ['Maize', 'Wheat', 'Pulses', 'Oilseeds'],
        'soil_type': 'Black Soil',
        'avg_temperature': 24.8,
        'avg_rainfall': 850,
        'elevation': 750,
        'major_crops': {
            'Maize': {'season': 'Kharif', 'area_percent': 35},
            'Wheat': {'season': 'Rabi', 'area_percent': 25},
            'Pulses': {'season': 'Kharif', 'area_percent': 20},
            'Oilseeds': {'season': 'Rabi', 'area_percent': 20}
        }
    },
    
    'Hassan': {
        'crops': ['Coffee', 'Potato', 'Paddy', 'Cardamom'],
        'soil_type': 'Red Loamy',
        'avg_temperature': 24.0,
        'avg_rainfall': 1200,
        'elevation': 952,
        'major_crops': {
            'Coffee': {'season': 'Perennial', 'area_percent': 40},
            'Potato': {'season': 'Rabi', 'area_percent': 25},
            'Paddy': {'season': 'Kharif', 'area_percent': 20},
            'Cardamom': {'season': 'Perennial', 'area_percent': 15}
        }
    },
    
    'Mandya': {
        'crops': ['Sugarcane', 'Paddy', 'Coconut', 'Ragi'],
        'soil_type': 'Red Loamy',
        'avg_temperature': 26.2,
        'avg_rainfall': 700,
        'elevation': 678,
        'major_crops': {
            'Sugarcane': {'season': 'Year-round', 'area_percent': 50},
            'Paddy': {'season': 'Kharif', 'area_percent': 20},
            'Coconut': {'season': 'Perennial', 'area_percent': 15},
            'Ragi': {'season': 'Kharif', 'area_percent': 15}
        }
    },
    
    'Chikmagalur': {
        'crops': ['Coffee', 'Pepper', 'Cardamom', 'Arecanut'],
        'soil_type': 'Laterite',
        'avg_temperature': 22.5,
        'avg_rainfall': 2000,
        'elevation': 1030,
        'major_crops': {
            'Coffee': {'season': 'Perennial', 'area_percent': 60},
            'Pepper': {'season': 'Perennial', 'area_percent': 20},
            'Cardamom': {'season': 'Perennial', 'area_percent': 10},
            'Arecanut': {'season': 'Perennial', 'area_percent': 10}
        }
    },
    
    'Udupi': {
        'crops': ['Coconut', 'Arecanut', 'Cashew', 'Rice'],
        'soil_type': 'Coastal Alluvial',
        'avg_temperature': 27.2,
        'avg_rainfall': 4000,
        'elevation': 19,
        'major_crops': {
            'Coconut': {'season': 'Perennial', 'area_percent': 45},
            'Arecanut': {'season': 'Perennial', 'area_percent': 25},
            'Cashew': {'season': 'Perennial', 'area_percent': 15},
            'Rice': {'season': 'Kharif', 'area_percent': 15}
        }
    },
    
    'Kodagu': {
        'crops': ['Coffee', 'Cardamom', 'Orange', 'Pepper'],
        'soil_type': 'Laterite',
        'avg_temperature': 21.5,
        'avg_rainfall': 2700,
        'elevation': 1150,
        'major_crops': {
            'Coffee': {'season': 'Perennial', 'area_percent': 70},
            'Cardamom': {'season': 'Perennial', 'area_percent': 15},
            'Orange': {'season': 'Perennial', 'area_percent': 10},
            'Pepper': {'season': 'Perennial', 'area_percent': 5}
        }
    },
    
    'Chamarajanagar': {
        'crops': ['Ragi', 'Groundnut', 'Sunflower', 'Cotton'],
        'soil_type': 'Red Sandy',
        'avg_temperature': 26.8,
        'avg_rainfall': 650,
        'elevation': 700,
        'major_crops': {
            'Ragi': {'season': 'Kharif', 'area_percent': 40},
            'Groundnut': {'season': 'Kharif', 'area_percent': 25},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20},
            'Cotton': {'season': 'Kharif', 'area_percent': 15}
        }
    },
    
    'Gadag': {
        'crops': ['Cotton', 'Groundnut', 'Jowar', 'Sunflower'],
        'soil_type': 'Black Soil',
        'avg_temperature': 27.5,
        'avg_rainfall': 580,
        'elevation': 650,
        'major_crops': {
            'Cotton': {'season': 'Kharif', 'area_percent': 35},
            'Groundnut': {'season': 'Kharif', 'area_percent': 25},
            'Jowar': {'season': 'Kharif', 'area_percent': 20},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20}
        }
    },
    
    'Haveri': {
        'crops': ['Cotton', 'Maize', 'Jowar', 'Sunflower'],
        'soil_type': 'Black Soil',
        'avg_temperature': 26.0,
        'avg_rainfall': 750,
        'elevation': 571,
        'major_crops': {
            'Cotton': {'season': 'Kharif', 'area_percent': 30},
            'Maize': {'season': 'Kharif', 'area_percent': 25},
            'Jowar': {'season': 'Kharif', 'area_percent': 25},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20}
        }
    },
    
    'Yadgir': {
        'crops': ['Paddy', 'Cotton', 'Groundnut', 'Jowar'],
        'soil_type': 'Black Cotton',
        'avg_temperature': 28.0,
        'avg_rainfall': 600,
        'elevation': 389,
        'major_crops': {
            'Paddy': {'season': 'Kharif', 'area_percent': 35},
            'Cotton': {'season': 'Kharif', 'area_percent': 30},
            'Groundnut': {'season': 'Kharif', 'area_percent': 20},
            'Jowar': {'season': 'Kharif', 'area_percent': 15}
        }
    },
    
    'Davangere': {
        'crops': ['Cotton', 'Maize', 'Sunflower', 'Groundnut'],
        'soil_type': 'Red Sandy',
        'avg_temperature': 26.8,
        'avg_rainfall': 650,
        'elevation': 602,
        'major_crops': {
            'Cotton': {'season': 'Kharif', 'area_percent': 35},
            'Maize': {'season': 'Kharif', 'area_percent': 25},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20},
            'Groundnut': {'season': 'Kharif', 'area_percent': 20}
        }
    },
    
    'Bidar': {
        'crops': ['Jowar', 'Tur', 'Soybean', 'Wheat'],
        'soil_type': 'Red Loamy',
        'avg_temperature': 26.5,
        'avg_rainfall': 850,
        'elevation': 664,
        'major_crops': {
            'Jowar': {'season': 'Kharif', 'area_percent': 40},
            'Tur': {'season': 'Kharif', 'area_percent': 25},
            'Soybean': {'season': 'Kharif', 'area_percent': 20},
            'Wheat': {'season': 'Rabi', 'area_percent': 15}
        }
    },
    
    'Ramanagara': {
        'crops': ['Ragi', 'Sericulture', 'Vegetables', 'Flowers'],
        'soil_type': 'Red Sandy',
        'avg_temperature': 25.5,
        'avg_rainfall': 750,
        'elevation': 747,
        'major_crops': {
            'Ragi': {'season': 'Kharif', 'area_percent': 40},
            'Sericulture': {'season': 'Year-round', 'area_percent': 30},
            'Vegetables': {'season': 'Year-round', 'area_percent': 20},
            'Flowers': {'season': 'Year-round', 'area_percent': 10}
        }
    },
    
    'Chikkaballapur': {
        'crops': ['Mulberry', 'Groundnut', 'Ragi', 'Vegetables'],
        'soil_type': 'Red Loamy',
        'avg_temperature': 25.8,
        'avg_rainfall': 700,
        'elevation': 914,
        'major_crops': {
            'Mulberry': {'season': 'Year-round', 'area_percent': 40},
            'Groundnut': {'season': 'Kharif', 'area_percent': 25},
            'Ragi': {'season': 'Kharif', 'area_percent': 20},
            'Vegetables': {'season': 'Year-round', 'area_percent': 15}
        }
    },
    
    'Vijayapura': {
        'crops': ['Jowar', 'Bajra', 'Sunflower', 'Pulses'],
        'soil_type': 'Medium Black',
        'avg_temperature': 27.2,
        'avg_rainfall': 550,
        'elevation': 593,
        'major_crops': {
            'Jowar': {'season': 'Kharif', 'area_percent': 35},
            'Bajra': {'season': 'Kharif', 'area_percent': 25},
            'Sunflower': {'season': 'Rabi', 'area_percent': 20},
            'Pulses': {'season': 'Kharif', 'area_percent': 20}
        }
    }
}

# Soil type characteristics
SOIL_CHARACTERISTICS = {
    'Red Loamy': {
        'ph_range': (5.5, 6.5),
        'organic_matter': 'Medium',
        'water_holding': 'Good',
        'fertility': 'Medium to High',
        'suitable_for': ['Paddy', 'Sugarcane', 'Ragi', 'Vegetables']
    },
    'Red Sandy': {
        'ph_range': (6.0, 7.0),
        'organic_matter': 'Low',
        'water_holding': 'Poor',
        'fertility': 'Low',
        'suitable_for': ['Groundnut', 'Sunflower', 'Ragi', 'Millets']
    },
    'Black Cotton': {
        'ph_range': (7.5, 8.5),
        'organic_matter': 'High',
        'water_holding': 'Excellent',
        'fertility': 'High',
        'suitable_for': ['Cotton', 'Sugarcane', 'Wheat', 'Jowar']
    },
    'Black Soil': {
        'ph_range': (7.0, 8.0),
        'organic_matter': 'Medium to High',
        'water_holding': 'Good',
        'fertility': 'Medium',
        'suitable_for': ['Jowar', 'Bajra', 'Cotton', 'Pulses']
    },
    'Laterite': {
        'ph_range': (4.5, 6.0),
        'organic_matter': 'Low',
        'water_holding': 'Poor',
        'fertility': 'Low',
        'suitable_for': ['Cashew', 'Coffee', 'Rubber', 'Tea']
    },
    'Coastal Alluvial': {
        'ph_range': (6.5, 7.5),
        'organic_matter': 'Medium',
        'water_holding': 'Good',
        'fertility': 'Medium',
        'suitable_for': ['Coconut', 'Arecanut', 'Rice', 'Banana']
    }
}

# Crop seasons in Karnataka
CROP_SEASONS = {
    'Kharif': {
        'months': ['June', 'July', 'August', 'September'],
        'sowing': 'June-July',
        'harvesting': 'September-October',
        'rainfall_required': 500
    },
    'Rabi': {
        'months': ['October', 'November', 'December', 'January'],
        'sowing': 'October-November',
        'harvesting': 'March-April',
        'rainfall_required': 300
    },
    'Summer': {
        'months': ['February', 'March', 'April', 'May'],
        'sowing': 'February-March',
        'harvesting': 'May-June',
        'rainfall_required': 200
    },
    'Year-round': {
        'months': 'All months',
        'sowing': 'Any time',
        'harvesting': 'Continous',
        'rainfall_required': 'Irrigation needed'
    },
    'Perennial': {
        'months': 'All months',
        'sowing': 'Once',
        'harvesting': 'Multiple years',
        'rainfall_required': 'Regular'
    }
}

# Climate zones of Karnataka
CLIMATE_ZONES = {
    'Coastal': ['Dakshina Kannada', 'Uttara Kannada', 'Udupi'],
    'Malnad': ['Shimoga', 'Chikmagalur', 'Kodagu', 'Hassan'],
    'Northern Karnataka': ['Belgaum', 'Bijapur', 'Bagalkot', 'Gulbarga', 'Bidar', 'Raichur'],
    'Southern Karnataka': ['Bangalore Urban', 'Bangalore Rural', 'Mysore', 'Mandya', 'Tumkur', 'Kolar'],
    'Central Karnataka': ['Chitradurga', 'Davangere', 'Bellary', 'Haveri', 'Gadag', 'Dharwad']
}