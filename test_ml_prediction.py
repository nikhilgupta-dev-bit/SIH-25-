"""
Test script for ML Harvest Prediction System
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import asyncio
import json
from app.ml.harvest_model import harvest_service

async def test_harvest_prediction():
    """Test harvest prediction functionality"""
    
    print("🌾 Testing FarmVerse ML Harvest Prediction System")
    print("=" * 50)
    
    # Test data for wheat farming in Punjab
    test_data = {
        "state": "Punjab",
        "crop_type": "Wheat",
        "total_area_hectares": 5.0,
        "irrigated_area_hectares": 4.5,
        "soil_type": "Loamy",
        "soil_ph": 6.8,
        "organic_matter_percent": 2.5,
        "annual_rainfall_mm": 650,
        "avg_temperature_celsius": 22,
        "humidity_percent": 60,
        "farmer_experience_years": 12,
        "previous_yield_tons_per_hectare": 4.0,
        "seed_quality": "Certified",
        "fertilizer_type": "Mixed",
        "market_distance_km": 18,
        "storage_facility_available": True,
        "credit_access": True,
        "insurance_coverage": True,
        "modern_equipment": True,
        "weather_monitoring": True,
        "expert_consultation_access": True,
        "pest_history": "Low",
        "disease_history": "Low",
        "flood_risk": "Low",
        "drought_risk": "Medium"
    }
    
    try:
        # Test 1: Basic prediction
        print("🎯 Test 1: Harvest Feasibility Prediction")
        result = await harvest_service.predict_harvest_feasibility(test_data)
        
        print(f"✅ Feasible: {result['is_feasible']}")
        print(f"📊 Score: {result['feasibility_score']:.1f}%")
        print(f"🎯 Confidence: {result['confidence']:.2f}")
        print(f"🔧 Model: {result['model_used']}")
        
        print("\n💡 Key Insights:")
        for insight in result['insights'][:3]:
            print(f"  • {insight}")
        
        print("\n📋 Recommendations:")
        for rec in result['recommendations'][:3]:
            print(f"  • {rec}")
        
        print("\n" + "=" * 50)
        
        # Test 2: Crop recommendations
        print("🌱 Test 2: Crop Recommendations")
        
        location_data = {
            "state": "Maharashtra",
            "total_area_hectares": 3.0,
            "soil_type": "Black",
            "soil_ph": 7.2,
            "annual_rainfall_mm": 1200,
            "avg_temperature_celsius": 28,
            "farmer_experience_years": 8,
            "irrigation_available": True,
            "storage_facility_available": False,
            "credit_access": True
        }
        
        recommendations = await harvest_service.get_crop_recommendations(location_data)
        
        print(f"✅ Generated {len(recommendations['recommended_crops'])} recommendations")
        
        print("\n🏆 Top 3 Recommended Crops:")
        for i, crop in enumerate(recommendations['recommended_crops'][:3], 1):
            print(f"\n{i}. {crop['crop']} (Score: {crop['feasibility_score']:.1f}%)")
            print(f"   💰 Investment: ₹{crop['investment_required']:,}/hectare")
            print(f"   📈 Market Demand: {crop['market_demand']}")
            print(f"   🎯 Yield Potential: {crop['yield_potential']['min']}-{crop['yield_potential']['max']} tons/ha")
        
        print("\n" + "=" * 50)
        
        # Test 3: Model information
        print("🔍 Test 3: Model Information")
        model_info = harvest_service.get_model_info()
        
        print(f"📊 ML Available: {model_info['ml_available']}")
        print(f"🎓 Model Trained: {model_info['model_trained']}")
        print(f"⚙️ Prediction Method: {model_info['prediction_method']}")
        print(f"📋 Features: {len(model_info['features_supported'])} types supported")
        
        print("\n" + "=" * 50)
        
        # Test 4: Edge case - challenging conditions
        print("🚨 Test 4: Challenging Conditions Test")
        
        challenging_data = {
            "state": "Rajasthan",
            "crop_type": "Rice",  # Not ideal for desert state
            "total_area_hectares": 2.0,
            "soil_type": "Sandy",
            "soil_ph": 8.2,  # High pH
            "annual_rainfall_mm": 300,  # Low rainfall
            "avg_temperature_celsius": 42,  # High temperature
            "farmer_experience_years": 2,  # Low experience
            "irrigation_available": False,  # No irrigation
            "storage_facility_available": False,
            "credit_access": False,
            "pest_history": "High",
            "drought_risk": "High"
        }
        
        challenging_result = await harvest_service.predict_harvest_feasibility(challenging_data)
        
        print(f"❌ Feasible: {challenging_result['is_feasible']}")
        print(f"📊 Score: {challenging_result['feasibility_score']:.1f}%")
        print(f"⚠️ Key Issues:")
        for insight in challenging_result['insights'][:2]:
            print(f"  • {insight}")
        
        print("\n🎉 All Tests Completed Successfully!")
        print("✅ ML Harvest Prediction System is Working!")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(test_harvest_prediction())
    print(f"\n{'✅ SUCCESS' if success else '❌ FAILED'}: ML Prediction System Test")
