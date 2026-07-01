"""
Marketplace integration utilities
"""

import random
from datetime import datetime, timedelta
import numpy as np

class MarketplaceIntegration:
    """Handles marketplace data and integrations"""
    
    def __init__(self):
        self.categories = [
            'Crops', 'Seeds', 'Fertilizers', 'Equipment', 'Tools',
            'Irrigation', 'Pesticides', 'Services', 'Livestock'
        ]
        
        self.locations = [
            'All India', 'North India', 'South India', 'East India', 'West India',
            'Punjab', 'Haryana', 'Uttar Pradesh', 'Madhya Pradesh', 'Maharashtra',
            'Karnataka', 'Tamil Nadu', 'Andhra Pradesh', 'Telangana', 'Gujarat'
        ]
        
        # Sample crop prices (per kg)
        self.crop_prices = {
            'Rice': {'min': 25, 'max': 35, 'current': 30},
            'Wheat': {'min': 20, 'max': 28, 'current': 24},
            'Maize': {'min': 18, 'max': 25, 'current': 22},
            'Cotton': {'min': 55, 'max': 75, 'current': 65},
            'Sugarcane': {'min': 3, 'max': 4, 'current': 3.5},
            'Soybean': {'min': 35, 'max': 45, 'current': 40},
            'Tomato': {'min': 10, 'max': 50, 'current': 25},
            'Potato': {'min': 15, 'max': 30, 'current': 20},
            'Barley': {'min': 22, 'max': 30, 'current': 26},
            'Groundnut': {'min': 60, 'max': 80, 'current': 70}
        }
    
    def get_product_listings(self, category=None, location=None, max_price=None):
        """Get product listings with optional filters"""
        # Sample product data
        products = [
            {
                'id': 1,
                'name': 'Premium Basmati Rice',
                'category': 'Crops',
                'description': 'High-quality basmati rice, export grade',
                'price': 3200,
                'unit': 'quintal',
                'quantity': 50,
                'location': 'Punjab',
                'seller': 'Green Fields Farm',
                'rating': 4.5,
                'image': 'rice.jpg',
                'date_posted': '2024-12-01'
            },
            {
                'id': 2,
                'name': 'Wheat Seeds (HD-2967)',
                'category': 'Seeds',
                'description': 'High-yield wheat seeds, certified quality',
                'price': 5500,
                'unit': '50kg bag',
                'quantity': 100,
                'location': 'Haryana',
                'seller': 'Seed Corporation',
                'rating': 4.8,
                'image': 'wheat_seeds.jpg',
                'date_posted': '2024-11-28'
            },
            {
                'id': 3,
                'name': 'DAP Fertilizer',
                'category': 'Fertilizers',
                'description': 'Diammonium phosphate fertilizer',
                'price': 1350,
                'unit': '50kg bag',
                'quantity': 200,
                'location': 'Uttar Pradesh',
                'seller': 'Fertilizer Depot',
                'rating': 4.3,
                'image': 'fertilizer.jpg',
                'date_posted': '2024-11-25'
            },
            {
                'id': 4,
                'name': 'Tractor (John Deere 5050D)',
                'category': 'Equipment',
                'description': '50 HP tractor, excellent condition',
                'price': 850000,
                'unit': 'piece',
                'quantity': 1,
                'location': 'Maharashtra',
                'seller': 'Farm Equipment Co.',
                'rating': 4.7,
                'image': 'tractor.jpg',
                'date_posted': '2024-11-20'
            },
            {
                'id': 5,
                'name': 'Cotton (Premium Quality)',
                'category': 'Crops',
                'description': 'Long staple cotton, ready for processing',
                'price': 6800,
                'unit': 'quintal',
                'quantity': 30,
                'location': 'Gujarat',
                'seller': 'Cotton Growers Association',
                'rating': 4.6,
                'image': 'cotton.jpg',
                'date_posted': '2024-11-18'
            },
            {
                'id': 6,
                'name': 'Drip Irrigation Kit',
                'category': 'Irrigation',
                'description': 'Complete drip irrigation system for 1 acre',
                'price': 25000,
                'unit': 'kit',
                'quantity': 15,
                'location': 'Karnataka',
                'seller': 'Irrigation Solutions',
                'rating': 4.4,
                'image': 'drip.jpg',
                'date_posted': '2024-11-15'
            }
        ]
        
        # Apply filters
        filtered = products
        
        if category and category != 'all':
            filtered = [p for p in filtered if p['category'].lower() == category.lower()]
        
        if location and location != 'all':
            filtered = [p for p in filtered if location.lower() in p['location'].lower()]
        
        if max_price:
            filtered = [p for p in filtered if p['price'] <= max_price]
        
        return filtered
    
    def get_crop_prices(self, crop_name, location=None):
        """Get current and historical prices for a crop"""
        if crop_name not in self.crop_prices:
            crop_name = 'Wheat'  # Default
        
        price_data = self.crop_prices[crop_name].copy()
        
        # Add location-specific adjustment
        location_premium = 1.0
        if location:
            if 'Punjab' in location or 'Haryana' in location:
                location_premium = 1.05  # 5% premium
            elif 'South' in location:
                location_premium = 0.95  # 5% discount
        
        price_data['current'] *= location_premium
        price_data['min'] *= location_premium
        price_data['max'] *= location_premium
        
        # Add historical data
        historical = []
        for i in range(6, 0, -1):
            date = (datetime.now() - timedelta(days=i*30)).strftime('%Y-%m')
            # Random variation around current price
            variation = random.uniform(0.9, 1.1)
            historical.append({
                'month': date,
                'price': round(price_data['current'] * variation, 2)
            })
        
        return {
            'crop': crop_name,
            'current_price': round(price_data['current'], 2),
            'price_range': f"{price_data['min']} - {price_data['max']}",
            'unit': '₹/kg',
            'historical': historical,
            'market_trend': self._get_market_trend(historical),
            'location_effect': f"{'Premium' if location_premium > 1 else 'Discount'} in {location or 'All India'}"
        }
    
    def _get_market_trend(self, historical_data):
        """Analyze market trend from historical data"""
        if len(historical_data) < 2:
            return 'Stable'
        
        prices = [d['price'] for d in historical_data]
        current = prices[-1]
        previous = prices[-2]
        
        if current > previous * 1.05:
            return 'Increasing'
        elif current < previous * 0.95:
            return 'Decreasing'
        else:
            return 'Stable'
    
    def get_price_trends(self, crop_name):
        """Get price trends for a crop"""
        trend_data = {
            'Rice': 'Increasing due to high demand',
            'Wheat': 'Stable with seasonal variation',
            'Maize': 'Decreasing due to good harvest',
            'Cotton': 'Increasing due to export demand',
            'Sugarcane': 'Stable with government support',
            'Tomato': 'Volatile - check daily prices',
            'Potato': 'Decreasing due to oversupply'
        }
        
        return trend_data.get(crop_name, 'No trend data available')
    
    def calculate_profitability(self, crop_data):
        """Calculate crop profitability"""
        crop_name = crop_data['crop_name']
        area = crop_data['area']  # in hectares
        
        # Get yield estimate (tons/hectare)
        yield_estimates = {
            'Rice': 4.0,
            'Wheat': 3.5,
            'Maize': 3.0,
            'Cotton': 2.0,
            'Sugarcane': 60.0,
            'Tomato': 25.0,
            'Potato': 20.0,
            'Soybean': 2.5
        }
        
        expected_yield = crop_data.get('expected_yield', 
                                     yield_estimates.get(crop_name, 2.0))
        
        # Calculate revenue
        market_price = crop_data.get('market_price', 
                                   self.crop_prices.get(crop_name, {}).get('current', 20))
        
        total_yield = expected_yield * area  # tons
        revenue = total_yield * 1000 * market_price  # Convert tons to kg
        
        # Calculate costs
        seed_cost = crop_data.get('seed_cost', 0)
        fertilizer_cost = crop_data.get('fertilizer_cost', 0)
        labor_cost = crop_data.get('labor_cost', 0)
        irrigation_cost = crop_data.get('irrigation_cost', 0)
        pesticide_cost = crop_data.get('pesticide_cost', 0)
        equipment_cost = crop_data.get('equipment_cost', 0)
        
        total_cost = (seed_cost + fertilizer_cost + labor_cost + 
                     irrigation_cost + pesticide_cost + equipment_cost)
        
        # Calculate profit
        profit = revenue - total_cost
        profit_margin = (profit / revenue * 100) if revenue > 0 else 0
        
        # Return on investment
        roi = (profit / total_cost * 100) if total_cost > 0 else 0
        
        return {
            'crop': crop_name,
            'area_hectares': area,
            'expected_yield_tons': total_yield,
            'revenue': round(revenue, 2),
            'total_cost': round(total_cost, 2),
            'profit': round(profit, 2),
            'profit_margin': round(profit_margin, 1),
            'roi_percentage': round(roi, 1),
            'break_even_yield': round(total_cost / (market_price * 1000), 2),
            'recommendation': self._get_profitability_recommendation(profit_margin)
        }
    
    def _get_profitability_recommendation(self, profit_margin):
        """Get recommendation based on profit margin"""
        if profit_margin > 30:
            return "Highly profitable - Recommended for investment"
        elif profit_margin > 15:
            return "Moderately profitable - Good option"
        elif profit_margin > 0:
            return "Low profitability - Consider other crops"
        else:
            return "Not profitable - Avoid or reduce costs"
    
    def post_listing(self, product_data, user_id):
        """Post a new product listing"""
        # In production, this would save to database
        listing_id = random.randint(1000, 9999)
        
        return {
            'success': True,
            'listing_id': listing_id,
            'message': 'Product listed successfully',
            'product': {
                **product_data,
                'id': listing_id,
                'user_id': user_id,
                'date_posted': datetime.now().strftime('%Y-%m-%d'),
                'status': 'active'
            }
        }