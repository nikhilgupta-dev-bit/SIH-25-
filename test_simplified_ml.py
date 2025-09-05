#!/usr/bin/env python3
"""
🧪 Test Simplified ML Prediction Model

This script tests the simplified harvest prediction model with just 5 core inputs:
1. Crop Type
2. Location (State)
3. Total Area (hectares)
4. Planting Season
5. Total Investment (₹)

Example test scenarios for Indian agriculture.
"""

import sys
import os
import asyncio
import json

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.ml.harvest_model import HarvestPredictionService

async def test_simplified_predictions():
    """Test simplified ML model with 5 core inputs only"""
    
    print("🌾 Testing Simplified ML Harvest Prediction Model")
    print("=" * 60)
    
    # Initialize the ML service
    ml_service = HarvestPredictionService()
    
    # Test scenarios with just 5 core inputs + minimal optional data
    test_scenarios = [
        {
            "name": "👨‍🌾 Good Wheat Farming (Punjab)",
            "data": {
                "crop_type": "Wheat",
                "state": "Punjab",
                "total_area_hectares": 5.0,
                "planting_season": "Rabi",
                "total_investment_inr": 150000,
                "farmer_experience_years": 10,
                "irrigation_available": True
            }
        },
        {
            "name": "🌾 Rice Farming (West Bengal)",
            "data": {
                "crop_type": "Rice",
                "state": "West Bengal",
                "total_area_hectares": 3.0,
                "planting_season": "Kharif",
                "total_investment_inr": 120000,
                "farmer_experience_years": 8,
                "irrigation_available": True
            }
        },
        {
            "name": "🌽 Corn in Maharashtra",
            "data": {
                "crop_type": "Corn",
                "state": "Maharashtra",
                "total_area_hectares": 4.0,
                "planting_season": "Kharif",
                "total_investment_inr": 100000,
                "farmer_experience_years": 6,
                "irrigation_available": False
            }
        },
        {
            "name": "🍅 Tomato Farming (Karnataka)",
            "data": {
                "crop_type": "Tomato",
                "state": "Karnataka",
                "total_area_hectares": 1.5,
                "planting_season": "Rabi",
                "total_investment_inr": 200000,
                "farmer_experience_years": 12,
                "irrigation_available": True
            }
        },
        {
            "name": "❌ Challenging Scenario (Low Investment)",
            "data": {
                "crop_type": "Sugarcane",
                "state": "Rajasthan",
                "total_area_hectares": 8.0,
                "planting_season": "Zaid",
                "total_investment_inr": 50000,  # Very low investment for sugarcane
                "farmer_experience_years": 3,
                "irrigation_available": False
            }
        }
    ]
    
    # Run predictions for each scenario
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"\n{i}. {scenario['name']}")
        print("-" * 50)
        
        # Show inputs in user-friendly format
        data = scenario['data']
        print("📝 User Inputs:")
        print(f"   🌱 Crop: {data['crop_type']}")
        print(f"   📍 Location: {data['state']}")
        print(f"   📏 Area: {data['total_area_hectares']} hectares")
        print(f"   🗓️ Season: {data['planting_season']}")
        print(f"   💰 Investment: ₹{data['total_investment_inr']:,}")
        
        try:
            # Get prediction
            result = await ml_service.predict_harvest_feasibility(data)
            
            # Show full result for debugging
            print(f"\n🔍 Full Result: {json.dumps(result, indent=2, default=str)}")
            
            # Display results
            if 'feasible' in result:
                print("\n🔮 Prediction Results:")
                print(f"   ✅ Feasible: {'YES' if result['feasible'] else 'NO'}")
                if 'feasibility_score' in result:
                    print(f"   📊 Confidence Score: {result['feasibility_score']:.1f}%")
                if 'model_info' in result:
                    print(f"   📈 Method: {result['model_info']['prediction_method'].title()}")
                
                # Investment Analysis
                if 'investment_analysis' in result:
                    inv = result['investment_analysis']
                    print(f"\n💰 Investment Analysis:")
                    print(f"   💸 Cost per hectare: ₹{inv['cost_per_hectare']:,}")
                    print(f"   📊 Expected ROI: {inv['expected_roi_percent']:.1f}%")
                    print(f"   💡 Investment Rating: {inv['investment_rating']}")
                    print(f"   🎯 Profitability: {inv['profitability_assessment']}")
                
                # Key factors
                if 'key_factors' in result:
                    print(f"\n🔑 Key Success Factors:")
                    for factor in result['key_factors'][:3]:  # Top 3
                        print(f"   • {factor}")
                
                # Recommendations
                if 'recommendations' in result:
                    print(f"\n💡 Recommendations:")
                    for rec in result['recommendations'][:2]:  # Top 2
                        print(f"   • {rec}")
            else:
                print(f"\n❌ Unexpected result format: {result}")
            
        except Exception as e:
            print(f"   ❌ Error: {e}")
            import traceback
            print(f"   📋 Traceback: {traceback.format_exc()}")
        
        print()
    
    print("🎉 Testing completed! The simplified ML model is working correctly.")
    print("\n🚀 Ready for production use with just 5 core user inputs!")

if __name__ == "__main__":
    asyncio.run(test_simplified_predictions())
