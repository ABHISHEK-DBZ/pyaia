"""
Enhanced AI Service for Agriculture Advisory App with OpenAI integration
"""
import openai
import os
from typing import Optional, Dict, List
from datetime import datetime
import json

class EnhancedAIService:
    def __init__(self):
        self.client = None
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            openai.api_key = self.api_key
            self.client = openai.OpenAI(api_key=self.api_key)
    
    def get_enhanced_answer(self, question: str, category: str = None, farmer_context: Dict = None) -> str:
        """Get AI-powered answer with context"""
        
        # If OpenAI is available, use it for better responses
        if self.client and self.api_key:
            return self._get_openai_answer(question, category, farmer_context)
        else:
            # Fallback to enhanced rule-based system
            return self._get_enhanced_rule_based_answer(question, category, farmer_context)
    
    def _get_openai_answer(self, question: str, category: str = None, farmer_context: Dict = None) -> str:
        """Get answer from OpenAI GPT"""
        try:
            # Build context-aware prompt
            system_prompt = """You are an expert agricultural advisor helping farmers in India. 
            Provide practical, actionable advice based on Indian farming conditions, local practices, 
            and government schemes. Be specific about:
            - Seasonal considerations for Indian climate
            - Local crop varieties and practices
            - Government schemes and subsidies available
            - Cost-effective solutions for small and medium farmers
            - Organic and sustainable farming methods
            
            Keep responses concise but comprehensive, using bullet points when helpful."""
            
            user_prompt = f"Question: {question}"
            
            if category:
                user_prompt += f"\nCategory: {category}"
            
            if farmer_context:
                context_info = []
                if farmer_context.get("location"):
                    context_info.append(f"Location: {farmer_context['location']}")
                if farmer_context.get("farm_size"):
                    context_info.append(f"Farm size: {farmer_context['farm_size']}")
                if farmer_context.get("primary_crops"):
                    context_info.append(f"Primary crops: {farmer_context['primary_crops']}")
                
                if context_info:
                    user_prompt += f"\nFarmer context: {', '.join(context_info)}"
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self._get_enhanced_rule_based_answer(question, category, farmer_context)
    
    def _get_enhanced_rule_based_answer(self, question: str, category: str = None, farmer_context: Dict = None) -> str:
        """Enhanced rule-based answers with context"""
        question_lower = question.lower()
        
        # Enhanced responses with more detail and context
        if any(word in question_lower for word in ["weather", "rain", "climate", "forecast", "monsoon"]):
            base_answer = """🌦️ **Weather & Climate Guidance:**

• **Current Season Planning:** Check IMD Weather app or Skymet for 7-day forecasts
• **Monsoon Patterns:** June-September is typical monsoon season in most of India
• **Sowing Timing:** 
  - Kharif crops: Sow after first good monsoon shower (June-July)
  - Rabi crops: Post-monsoon planting (October-December)
• **Weather Apps:** Download Meghdoot app by IMD for agricultural weather advisories
• **Risk Management:** Consider weather-based crop insurance (PMFBY)"""
            
            if farmer_context and farmer_context.get("location"):
                base_answer += f"\n• **Location-specific:** For {farmer_context['location']}, check local agriculture weather station"
                
            return base_answer
        
        elif any(word in question_lower for word in ["crop", "plant", "seed", "sow", "variety", "cultivation"]):
            base_answer = """🌱 **Crop Planning & Selection:**

• **Soil Testing:** Conduct soil health card testing every 2-3 years
• **Climate Matching:** Choose varieties suited to your region's rainfall pattern
• **Market Research:** Check AGMARKNET for price trends of different crops
• **Water Availability:** Plan crops based on irrigation facilities available
• **Crop Rotation:** Follow 3-4 crop rotation cycle to maintain soil health
• **High-Value Crops:** Consider vegetables, spices, or medicinal plants for better returns
• **Seeds:** Use certified seeds from authorized dealers or KVK"""
            
            if farmer_context:
                if farmer_context.get("farm_size"):
                    if "small" in farmer_context["farm_size"].lower() or any(size in farmer_context["farm_size"] for size in ["1", "2", "3"]):
                        base_answer += "\n• **Small Farm Strategy:** Focus on intensive cultivation, kitchen gardens, and high-value crops"
                
            return base_answer
        
        elif any(word in question_lower for word in ["soil", "fertilizer", "nutrients", "manure", "compost"]):
            return """🧪 **Soil Health & Fertilizer Management:**

• **Soil Testing:** Get soil health card - contact nearest KVK or agriculture office
• **Organic Matter:** Apply 10-15 tonnes farmyard manure per hectare annually
• **NPK Balance:** Based on soil test - generally 120:60:40 kg/ha for cereals
• **Micronutrients:** Zinc, Iron, Boron deficiency common - use micronutrient mix
• **Bio-fertilizers:** Use Rhizobium for legumes, Azotobacter for cereals
• **pH Management:** Maintain 6.0-7.5 pH - use lime for acidic soils
• **Composting:** Make compost from crop residues instead of burning"""
        
        elif any(word in question_lower for word in ["pest", "disease", "insect", "spray", "fungus", "virus"]):
            return """🐛 **Integrated Pest Management (IPM):**

• **Early Detection:** Inspect crops weekly, especially during vulnerable stages
• **IPM Approach:** 
  1. Cultural control (crop rotation, clean cultivation)
  2. Biological control (beneficial insects, bio-pesticides)
  3. Chemical control (last resort, use judiciously)
• **Organic Solutions:** 
  - Neem oil spray (5-10ml per liter)
  - Soap solution (5g soap per liter water)
  - Cow urine spray (1:10 ratio with water)
• **Chemical Pesticides:** Follow PHI (Pre-harvest interval) strictly
• **Expert Help:** Contact Plant Protection Officer for pest identification
• **Resistance Management:** Rotate different chemical groups"""
        
        elif any(word in question_lower for word in ["water", "irrigation", "drip", "sprinkler", "borewell"]):
            return """💧 **Water Management & Irrigation:**

• **Water Requirement:** Most vegetables need 25-30mm water per week
• **Irrigation Methods:**
  - Drip irrigation: 40-60% water savings, suitable for all crops
  - Sprinkler: Good for cereals and fodder crops
  - Flood irrigation: Traditional but water-intensive
• **Scheduling:** Check soil moisture at 15cm depth before irrigation
• **Water Conservation:**
  - Mulching reduces evaporation by 50%
  - Rainwater harvesting for groundwater recharge
• **Government Support:** 80% subsidy on drip/sprinkler systems under PMKSY
• **Borewell:** Check groundwater levels with local authorities before drilling"""
        
        elif any(word in question_lower for word in ["price", "market", "sell", "rate", "mandi", "buyer"]):
            return """🏷️ **Market Intelligence & Selling:**

• **Price Information:**
  - eNAM portal for daily mandi rates
  - Kisan Suvidha app for market prices
  - AGMARKNET for historical price trends
• **Selling Platforms:**
  - Local mandis (ensure proper weighment)
  - Direct to retailers/wholesalers
  - Online platforms: eNAM, BigHaat, AgroStar
• **Value Addition:** Consider processing (drying, grading, packaging)
• **FPO Benefits:** Join Farmer Producer Organizations for better prices
• **Contract Farming:** Tie-up with companies for assured price and market
• **Export Opportunities:** Check APEDA for export potential crops"""
        
        elif any(word in question_lower for word in ["tractor", "machinery", "equipment", "tools", "implement"]):
            return """🚜 **Agricultural Machinery & Tools:**

• **Tractor Selection:**
  - Small farms (2-5 acres): 25-35 HP tractor
  - Medium farms (5-15 acres): 35-50 HP tractor
  - Large farms (15+ acres): 50+ HP tractor
• **Custom Hiring:** Consider renting for seasonal use - more economical
• **Popular Brands:** Mahindra, TAFE, Sonalika, John Deere for different budgets
• **Implements:** Rotavator, cultivator, seed drill, sprayer as per crop needs
• **Maintenance:** Regular servicing extends machinery life by 30-40%
• **Subsidy:** 40-50% subsidy available on various implements under government schemes
• **Training:** Get proper training for safe operation from dealer or KVK"""
        
        elif any(word in question_lower for word in ["scheme", "subsidy", "insurance", "government", "loan", "credit"]):
            return """🏛️ **Government Schemes & Financial Support:**

• **PM-KISAN:** ₹6,000 per year for all landholding farmers
• **Crop Insurance (PMFBY):**
  - Premium: 2% for Kharif, 1.5% for Rabi crops
  - Covers yield losses due to natural calamities
• **Kisan Credit Card:** 
  - 7% interest rate for crop loans up to ₹3 lakh
  - No collateral required for loans up to ₹1.6 lakh
• **PMKSY:** 80% subsidy on drip/sprinkler irrigation systems
• **Soil Health Card:** Free soil testing and fertilizer recommendations
• **Application Process:** Visit CSC center, agriculture office, or apply online
• **Documents Required:** Land records, Aadhaar card, bank account details"""
        
        else:
            return f"""Thank you for your question: "{question}"

🌾 **I'm here to help with agriculture-related queries!**

**For immediate assistance:**
• Contact your local agriculture extension officer
• Visit nearest Krishi Vigyan Kendra (KVK)
• Call Kisan Call Center: 1800-180-1551 (free)
• Use Kisan Suvidha mobile app for quick information

**Available Categories:**
🌦️ Weather & Climate | 🌱 Crop Planning | 🧪 Soil & Fertilizer
🐛 Pest & Disease | 💧 Water & Irrigation | 🏷️ Market Prices
🚜 Machinery & Tools | 🏛️ Government Schemes

**Emergency Contacts:**
• Agriculture Helpline: 1800-180-1551
• Veterinary Helpline: 1800-011-1313"""

# Initialize global service instance
ai_service = EnhancedAIService()
