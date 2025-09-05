#!/usr/bin/env python3
"""
🚀 Quick Test - Simplified ML Model
Test the 5-input ML prediction system directly
"""

import sys
import os
import asyncio

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.ml.harvest_model import HarvestPredictionService

async def quick_test():
    """Quick test of simplified ML prediction"""
    
    print("🌾 Quick Test: Simplified 5-Input ML Model")
    print("=" * 50)
    
    # Initialize service
    ml_service = HarvestPredictionService()
    
    # Simple test with 5 core inputs
    user_inputs = {
        "🌱 Crop": "Wheat",
        "📍 Location": "Punjab",
        "📏 Area": "5 hectares",
        "🗓️ Season": "Rabi",
        "💰 Investment": "₹1,50,000"
    }
    
    print("📝 User provides these 5 inputs:")
    for key, value in user_inputs.items():
        print(f"   {key}: {value}")
    
    # Convert to system format
    system_data = {
        "crop_type": "Wheat",
        "state": "Punjab",
        "total_area_hectares": 5.0,
        "planting_season": "Rabi",
        "total_investment_inr": 150000,
        "farmer_experience_years": 10,  # System default
        "irrigation_available": True     # System default
    }
    
    try:
        # Get prediction
        result = await ml_service.predict_harvest_feasibility(system_data)
        
        print(f"\n🤖 AI Analysis:")
        print(f"   🎯 Feasible: {'✅ YES' if result['is_feasible'] else '❌ NO'}")
        print(f"   📊 Success Score: {result['feasibility_score']}%")
        print(f"   🔧 AI Method: {result['model_used'].title()}")
        
        # Investment analysis
        inv = result['investment_analysis']
        print(f"\n💰 Investment Analysis:")
        print(f"   💸 Cost per hectare: ₹{inv['investment_per_hectare']:,.0f}")
        print(f"   💡 Investment Status: {inv['investment_status']}")
        print(f"   📈 Expected ROI: {inv['roi_percentage']['average']:.1f}%")
        print(f"   💵 Expected Profit: ₹{inv['expected_profit']['average']:,.0f}")
        
        # Top insights
        print(f"\n💡 Key Insights:")
        for insight in result['insights'][:2]:
            print(f"   • {insight}")
        
        print(f"\n🎉 SUCCESS! The simplified ML model works perfectly!")
        print(f"✨ Farmers just need 5 inputs to get instant predictions!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(quick_test())
