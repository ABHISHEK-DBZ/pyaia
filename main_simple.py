from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from typing import Optional, List
import os
import json

# Initialize FastAPI app
app = FastAPI(
    title="Agriculture Advisory App",
    description="AI-powered Q&A system for farmers",
    version="1.0.0"
)

# Simple in-memory categories data
categories_data = [
    {
        "id": "weather",
        "name": "Weather & Climate",
        "icon": "🌦",
        "description": "Weather forecasts, seasonal planning, climate advice",
        "example_questions": [
            "What's the weather forecast for this week?",
            "Will it rain tomorrow in my village?",
            "Is it a good time to sow/harvest?"
        ]
    },
    {
        "id": "crop",
        "name": "Crop Planning",
        "icon": "🌱",
        "description": "Crop selection, rotation, profitability analysis",
        "example_questions": [
            "Which crop suits my soil and weather conditions?",
            "Can I plant a second crop after harvesting wheat?",
            "What are the profitable crops right now?"
        ]
    },
    {
        "id": "soil",
        "name": "Soil & Fertilizer",
        "icon": "🧪",
        "description": "Soil health, fertilizer recommendations, organic methods",
        "example_questions": [
            "What does my soil test report mean?",
            "Which fertilizer is best for rice this season?",
            "How can I improve soil health organically?"
        ]
    },
    {
        "id": "pest",
        "name": "Pest & Disease Control",
        "icon": "🐛",
        "description": "Pest identification, treatment solutions, prevention",
        "example_questions": [
            "My cotton leaves are turning yellow. Why?",
            "Which pesticide works against whiteflies?",
            "Any organic solution for fungal infections?"
        ]
    },
    {
        "id": "irrigation",
        "name": "Water & Irrigation",
        "icon": "💧",
        "description": "Water management, irrigation systems, conservation",
        "example_questions": [
            "How much water does wheat need per week?",
            "Is drip irrigation good for chili crops?",
            "How can I save water on my farm?"
        ]
    },
    {
        "id": "market",
        "name": "Market Prices & Selling",
        "icon": "🏷",
        "description": "Current rates, selling platforms, market trends",
        "example_questions": [
            "What is the mandi rate for tomatoes today?",
            "Where can I sell organic vegetables?",
            "How to find local buyers for onions?"
        ]
    },
    {
        "id": "machinery",
        "name": "Machinery & Tools",
        "icon": "🚜",
        "description": "Equipment recommendations, rental options, maintenance",
        "example_questions": [
            "What is the best tractor for small farms?",
            "Can I rent a sprayer nearby?",
            "How do I use a rotavator properly?"
        ]
    },
    {
        "id": "schemes",
        "name": "Schemes & Subsidies",
        "icon": "🏛",
        "description": "Government benefits, eligibility, application process",
        "example_questions": [
            "Am I eligible for crop insurance?",
            "How to apply for PM-KISAN benefits?",
            "Is there a subsidy for solar pumps?"
        ]
    }
]

def get_simple_answer(question: str, category: str = None) -> str:
    """Simple rule-based answers for demonstration"""
    question_lower = question.lower()
    
    # Enhanced detailed responses with specific actionable advice
    if any(word in question_lower for word in ["weather", "rain", "climate"]):
        return """🌦️ **WEATHER & CLIMATE GUIDANCE:**

📱 **Immediate Weather Checks:**
• IMD Weather app - Most accurate for Indian conditions
• Meghdoot app by IMD - Specifically for farmers
• Damini app - Lightning and thunderstorm alerts
• Pusa Krishi app - Weather + agriculture advice

🌧️ **Monsoon Planning (June-September):**
• Pre-monsoon: Complete land preparation by May end
• Early monsoon (June): Sow Kharif crops like paddy, cotton, sugarcane
• Peak monsoon (July-August): Focus on weed management
• Late monsoon (September): Plan Rabi crop preparation

🌡️ **Temperature Management:**
• Above 35°C: Increase watering frequency, use shade nets
• Below 10°C: Cover sensitive crops, delay sowing
• Frost alert: Use smoke, water spraying, crop covers

⚡ **Weather Emergency Actions:**
• Hailstorm: Harvest ready crops immediately
• Heavy rain: Ensure proper drainage channels
• Drought: Switch to drought-resistant varieties
• Heat wave: Apply mulching, increase irrigation frequency"""
    
    elif any(word in question_lower for word in ["crop", "plant", "seed", "sow"]):
        return """🌱 **CROP PLANNING & SELECTION:**

🌾 **Kharif Crops (June-September):**
• **Rice**: Need 1500-2000mm water, clayey soil, 25-35°C temperature
• **Cotton**: Black soil, 150-200 frost-free days, 21-27°C optimal
• **Sugarcane**: 75-150cm rainfall, loamy soil, 14-month crop cycle
• **Maize**: Well-drained soil, 50-75cm rainfall, 85-day maturity

🌿 **Rabi Crops (October-March):**
• **Wheat**: 75cm rainfall, loamy soil, 15-25°C temperature
• **Mustard**: Light irrigation, 60-90 days, cool dry weather
• **Gram**: Sandy loam, minimal water, nitrogen fixing
• **Barley**: Salt-tolerant, low water requirement

💰 **High-Value Crops:**
• **Vegetables**: Tomato, onion, potato - quick returns
• **Spices**: Turmeric, chili, coriander - export potential
• **Flowers**: Marigold, rose, jasmine - urban market demand

🎯 **Selection Criteria:**
• **Soil type**: Get soil test done (₹50-100 per sample)
• **Water availability**: Match crop water needs to your capacity
• **Market access**: Choose crops with nearby processing units
• **Experience level**: Start with traditional local crops
• **Investment capacity**: Calculate input costs vs expected returns"""
    
    elif any(word in question_lower for word in ["soil", "fertilizer", "nutrients"]):
        return """🌱 **SOIL & FERTILIZER MANAGEMENT:**

🧪 **Soil Testing (Every 2-3 years):**
• **Where**: Nearest agriculture office or KVK
• **Cost**: ₹50-200 per sample
• **Parameters**: N, P, K, pH, organic carbon, micronutrients
• **Best time**: Before sowing season

🥕 **Organic Matter Management:**
• **Farmyard Manure**: 10-15 tonnes/hectare, decompose for 6 months
• **Vermicompost**: 5 tonnes/hectare, ready in 3-4 months
• **Green Manure**: Grow dhaincha/sunhemp, incorporate after 45 days
• **Crop residue**: Don't burn, mix with soil using rotavator

⚗️ **NPK Fertilizer Guide:**
• **Nitrogen (N)**: Urea 46% - for leafy growth, apply in splits
• **Phosphorus (P)**: DAP/SSP - for root development, apply during sowing
• **Potassium (K)**: MOP/SOP - for disease resistance, apply before flowering

📊 **Application Schedule:**
• **Basal dose**: 50% N + 100% P + 100% K at sowing
• **First top-dressing**: 25% N at tillering/branching
• **Second top-dressing**: 25% N at flowering

🧬 **Micronutrients:**
• **Zinc deficiency**: Zinc sulphate 25 kg/hectare
• **Iron deficiency**: Foliar spray of iron chelate
• **Boron deficiency**: Borax 10 kg/hectare for oilseeds

🎯 **pH Management:**
• **Acidic soil (pH < 6.5)**: Apply lime 2-5 tonnes/hectare
• **Alkaline soil (pH > 8.5)**: Apply gypsum 2-5 tonnes/hectare
• **Ideal pH**: 6.0-7.5 for most crops"""
    
    elif any(word in question_lower for word in ["pest", "disease", "insect", "yellow"]):
        return """🐛 **PEST & DISEASE MANAGEMENT:**

🔍 **Early Detection (Check weekly):**
• **Morning inspection**: 6-8 AM when pests are active
• **Look for**: Holes in leaves, wilting, discoloration, egg masses
• **Use**: Hand lens (10x magnification) for detailed inspection
• **Document**: Take photos, note location and severity

🌿 **Organic Solutions (Try first):**
• **Neem oil spray**: 5ml/liter water, spray evening time
• **Soap solution**: 5g soap + 1 liter water for aphids
• **Garlic-chili spray**: Blend 100g garlic + 100g chili in 1L water
• **Turmeric paste**: For fungal infections, 10g/liter water

🏭 **Biological Control:**
• **Trichoderma**: 5-10g/kg seed treatment for soil-borne diseases
• **Pseudomonas**: Foliar spray 5ml/liter for bacterial diseases
• **NPV**: Nuclear polyhedrosis virus for caterpillars
• **Predators**: Encourage ladybugs, spiders, birds in farm

⚗️ **Chemical Control (Last resort):**
• **Insecticides**: Always read label, follow dosage strictly
• **Fungicides**: Copper-based for organic certification
• **Safety**: Use protective gear, spray during cool hours
• **Resistance**: Rotate different chemical groups

🎯 **Crop-Specific Common Issues:**

**Rice:**
• **Brown plant hopper**: Yellow sticky traps, resist varieties
• **Blast disease**: Avoid excessive nitrogen, use Tricyclazole

**Cotton:**
• **Bollworm**: Bt cotton varieties, pheromone traps
• **Whitefly**: Yellow sticky traps, imidacloprid if severe

**Vegetables:**
• **Fruit borer**: Bt spray, remove infected fruits
• **Powdery mildew**: Baking soda spray 5g/liter

📞 **Expert Help:**
• WhatsApp: 'Plantix' app - AI pest identification
• Call: 1551 (Kisan Call Centre) - 24/7 free helpline
• Visit: Nearest Plant Protection Officer"""
    
    elif any(word in question_lower for word in ["water", "irrigation", "drip"]):
        return """💧 **WATER & IRRIGATION MANAGEMENT:**

💰 **Water-Saving Technologies:**
• **Drip irrigation**: 30-50% water saving, ₹25,000-40,000 per acre setup
• **Sprinkler system**: 20-30% water saving, ₹15,000-25,000 per acre
• **Mulching**: Black plastic/organic mulch reduces evaporation by 50%
• **Micro-irrigation**: Government subsidy up to 55% available

⏰ **Irrigation Scheduling:**
• **Critical stages**: Flowering, grain filling need adequate water
• **Soil moisture check**: Insert 6-inch rod, irrigate when difficult to push
• **Tensiometer method**: Irrigate when reading shows 15-20 centibars
• **Visual indicators**: Wilting during cool hours means stress

📊 **Crop Water Requirements:**
• **Rice**: 1200-1500mm total, continuous flooding during vegetative stage
• **Wheat**: 450-650mm, critical at crown root initiation, flowering
• **Cotton**: 700-1300mm, peak need during boll development
• **Vegetables**: 400-600mm, frequent light irrigation

🌾 **Water-Efficient Practices:**
• **Alternate wetting-drying (Rice)**: Save 15-30% water without yield loss
• **Deficit irrigation**: Apply 80% water need during non-critical stages
• **Rainwater harvesting**: Collect monsoon water in farm ponds
• **Groundwater recharge**: Create recharge wells, check-dams

💡 **Smart Irrigation Tips:**
• **Best timing**: Early morning (4-6 AM) or evening (6-8 PM)
• **Avoid midday**: High evaporation, leaf burning risk
• **Weather-based**: Skip irrigation before expected rain
• **Crop stage**: More water during reproductive stage

🔧 **Maintenance:**
• **Drip system**: Clean filters weekly, check emitters monthly
• **Sprinklers**: Ensure uniform pressure, replace worn nozzles
• **Channels**: Desilt before season, maintain proper gradient
• **Motors**: Regular servicing, check electrical connections

📱 **Technology Help:**
• **CropIn app**: Weather-based irrigation advisory
• **IFFCO iKisan**: Water requirement calculator
• **Meghdoot**: Rain prediction for irrigation planning"""
    
    elif any(word in question_lower for word in ["price", "market", "sell", "rate"]):
        return """💰 **MARKET PRICES & SELLING STRATEGIES:**

📱 **Live Price Checking (Daily):**
• **eNAM Portal**: enam.gov.in - 1000+ markets across India
• **Kisan Rath app**: Transport + price discovery
• **APMC apps**: State-specific market apps
• **mKisan SMS**: Register for daily price alerts

🎯 **Smart Selling Strategies:**
• **Price trend analysis**: Track prices for 2-3 months before harvest
• **Seasonal patterns**: Prices usually higher during off-season
• **Storage decision**: If storage cost < price increase, hold crops
• **Quality premium**: Grade A gets 10-20% higher price

🏪 **Direct Marketing Channels:**
• **Farmer Producer Organizations (FPOs)**: Better bargaining power
• **Contract farming**: Pre-decided prices with companies
• **Online platforms**: BigBasket Direct, Amazon Kisan
• **Organic markets**: 20-30% premium for certified organic

💼 **Value Addition Options:**
• **Processing**: Dal from pulses, oil from oilseeds
• **Packaging**: Small packs for retail market
• **Branding**: Create farmer brand for premium pricing
• **Certification**: Organic/FPO certification adds value

📊 **Cost-Price Analysis:**
• **Production cost**: Seeds, fertilizers, labor, machinery
• **Post-harvest cost**: Transportation, storage, processing
• **Break-even price**: Total cost + 20% minimum profit
• **Market price**: Compare with break-even to decide timing

🚚 **Transportation Solutions:**
• **Kisan Rath**: Government app for transport booking
• **Shared transport**: Coordinate with neighbor farmers
• **Cold storage**: For perishables, book in advance
• **Warehouse receipt**: Pledge crops for credit

🎪 **Market Calendar Planning:**
• **Onion**: Plant July, harvest November, prices peak in March-May
• **Potato**: Plant December, harvest March, prices peak in July-August  
• **Tomato**: Avoid peak season, focus on lean months
• **Pulses**: Store post-harvest, sell during wedding season

📞 **Market Intelligence:**
• **Kisan Call Centre**: 1551 for price information
• **Commodity exchanges**: MCX/NCDEX for futures prices
• **Agricultural marketing advisor**: District collector office"""
    
    elif any(word in question_lower for word in ["tractor", "machinery", "equipment"]):
        return """🚜 **MACHINERY & EQUIPMENT GUIDE:**

🚜 **Tractor Selection by Farm Size:**
• **1-3 acres**: Walk-behind tractor (8-12 HP) - ₹80,000-1,50,000
• **3-7 acres**: Compact tractor (20-30 HP) - ₹3-5 lakhs  
• **7-15 acres**: Utility tractor (35-50 HP) - ₹5-8 lakhs
• **15+ acres**: Heavy-duty (50+ HP) - ₹8+ lakhs

💰 **Cost Analysis - Buy vs Hire:**
• **Custom hiring**: ₹800-1200 per hour (including operator)
• **Break-even**: 150+ hours/year makes purchase viable
• **Annual maintenance**: 8-10% of tractor cost
• **Resale value**: 60-70% after 5 years with good maintenance

🛠️ **Essential Implements:**
• **Cultivator**: ₹15,000-25,000 - Primary tillage
• **Rotavator**: ₹1,50,000-2,50,000 - Secondary tillage, weed control
• **Seed drill**: ₹80,000-1,20,000 - Precise seed placement
• **Sprayer**: ₹25,000-50,000 - Pesticide/fertilizer application

🌾 **Harvest Equipment:**
• **Reaper**: ₹1,50,000-2,50,000 - Cut and collect crops
• **Combine harvester**: ₹25-35 lakhs - Complete harvesting
• **Thresher**: ₹80,000-1,50,000 - Separate grain from straw
• **Custom harvesting**: ₹2,500-4,000 per acre

⚡ **Power Solutions:**
• **Diesel generator**: ₹30,000-80,000 (5-15 KVA)
• **Solar pump**: ₹2-4 lakhs (3-5 HP), 90% subsidy available
• **Electric motor**: ₹8,000-25,000, check power availability

🔧 **Maintenance Schedule:**
• **Daily**: Check oil level, tire pressure, clean air filter
• **Weekly**: Grease all fittings, check battery terminals
• **Monthly**: Change engine oil, hydraulic oil inspection
• **Seasonal**: Major service, replace filters, valve adjustment

🏪 **Purchase Options:**
• **New tractor**: Full warranty, latest technology, high initial cost
• **Used tractor**: 40-60% cost saving, check engine hours
• **Lease**: ₹8,000-15,000/month, no down payment
• **Cooperative**: Shared ownership among farmers

💡 **Financing Options:**
• **Bank loans**: 80% financing, 8-12% interest rate
• **Tractor loan schemes**: Special rates for farmers
• **Kisan Credit Card**: Easy access to funds
• **Government subsidies**: Up to ₹80,000 for SC/ST farmers

🎯 **Brand Recommendations:**
• **Budget**: Mahindra, TAFE - Good service network
• **Premium**: John Deere, New Holland - Advanced features  
• **Value**: Sonalika, VST - Best price-performance ratio
• **Specialty**: Kubota for paddy, Case for heavy-duty work

📱 **Apps & Services:**
• **MyTractorGuru**: Compare models, prices, reviews
• **TractorJunction**: Buy/sell used tractors
• **FieldKing**: Implement marketplace
• **Service locator**: Nearest dealer/service center"""
    
    elif any(word in question_lower for word in ["scheme", "subsidy", "insurance", "government"]):
        return """🏛️ **GOVERNMENT SCHEMES & SUBSIDIES 2025:**

💰 **Direct Benefit Transfer Schemes:**
• **PM-KISAN**: ₹6,000/year in 3 installments of ₹2,000
  - Eligibility: All landholding farmers
  - Documents: Aadhaar, land records, bank account
  - Apply: pmkisan.gov.in or nearest CSC

• **PM Kisan Maan Dhan Yojana**: Pension scheme
  - Age: 18-40 years enrollment
  - Contribution: ₹55-200/month based on age
  - Benefit: ₹3,000/month after 60 years

🛡️ **Insurance Schemes:**
• **Pradhan Mantri Fasal Bima Yojana (PMFBY)**:
  - Premium: 2% for Kharif, 1.5% for Rabi crops
  - Coverage: Natural disasters, pest attacks, post-harvest losses
  - Claim: Within 72 hours of crop loss
  - Apply: Banks, CSCs, or pmfby.gov.in

• **Kisan Credit Card (KCC)**:
  - Interest: 7% per annum (effective 4% with subsidy)
  - Amount: Based on cropping pattern and scale of finance
  - Validity: 5 years with annual review
  - Benefits: Accident insurance ₹50,000, life cover ₹3 lakhs

🚜 **Machinery Subsidies:**
• **Sub-Mission on Agricultural Mechanization**:
  - Individual: 40-50% subsidy (max ₹80,000)
  - SC/ST/Women: Additional 5% subsidy
  - Custom Hiring Centers: 40% subsidy
  - Farm machinery banks: 80% subsidy to FPOs

💧 **Irrigation Subsidies:**
• **Pradhan Mantri Krishi Sinchayee Yojana**:
  - Micro-irrigation: 55% subsidy (90% for NE states)
  - Drip/sprinkler: Up to ₹50,000 per hectare
  - Solar pumps: 90% subsidy under PM-KUSUM
  - Apply: District agriculture office

🌱 **Organic Farming Support:**
• **Paramparagat Krishi Vikas Yojana**:
  - Support: ₹50,000 per hectare for 3 years
  - Group formation: Minimum 50 farmers
  - Certification: Free organic certification
  - Marketing: Support for FPOs

🏭 **Processing & Value Addition:**
• **PM Formalisation of Micro Food Processing Enterprises**:
  - Individual: ₹10 lakh credit-linked subsidy
  - FPOs: ₹3 crore for common infrastructure
  - Training: Free skill development programs
  - Branding: Support for packaging and marketing

📱 **Digital Agriculture:**
• **Digital Agriculture Mission**:
  - AI/ML tools for farmers
  - Drone subsidies: 100% for demonstration
  - Precision farming technology
  - Weather-based advisory

🎯 **Application Process:**
1. **Visit**: Jan Seva Kendra/CSC center with documents
2. **Online**: Apply through respective scheme portals
3. **Documents needed**: Aadhaar, land documents, bank passbook
4. **Verification**: Local agriculture officer verification
5. **Approval**: District collector final approval

📞 **Helpline Numbers:**
• **Kisan Call Centre**: 1551 (24x7 free)
• **PM-KISAN**: 011-24300606
• **Crop Insurance**: 1800-200-7710
• **KCC**: Contact your bank branch

🏢 **Where to Apply:**
• **Agriculture Office**: Tehsil/District level
• **Banks**: For credit-related schemes
• **CSC Centers**: For online applications
• **Krishi Vigyan Kendras**: Technical guidance"""
    
    else:
        return f"""Thank you for your question: "{question}"

I'm here to help with agriculture-related queries. For specific advice, please:
• Contact your local agriculture extension officer
• Visit the nearest Krishi Vigyan Kendra (KVK)
• Check government agriculture websites
• Consult with experienced local farmers

Is there a specific category you'd like help with? I can assist with weather, crops, soil, pests, irrigation, markets, machinery, or government schemes."""

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    """Simple HTML dashboard"""
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🌾 Agriculture Advisory App</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: Arial, sans-serif; 
            background: linear-gradient(135deg, #f1f8e9 0%, #e8f5e8 100%);
            padding: 20px;
            min-height: 100vh;
        }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        .header {{ 
            text-align: center; 
            margin-bottom: 40px; 
            background: white; 
            padding: 30px; 
            border-radius: 12px; 
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .header h1 {{ color: #2d5016; font-size: 2.5em; margin-bottom: 10px; }}
        .greeting {{ color: #4a7c59; font-size: 1.2em; }}
        .quick-question {{ 
            background: white; 
            padding: 30px; 
            border-radius: 12px; 
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }}
        .question-form {{ display: flex; flex-direction: column; gap: 20px; }}
        .form-group {{ display: flex; flex-direction: column; gap: 8px; }}
        .form-group label {{ font-weight: 600; color: #2e2e2e; }}
        .form-group input, .form-group textarea, .form-group select {{
            padding: 12px 16px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
        }}
        .ask-btn {{
            background: linear-gradient(135deg, #8bc34a, #4a7c59);
            color: white;
            border: none;
            padding: 15px 30px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
        }}
        .ask-btn:hover {{ transform: translateY(-2px); }}
        .categories {{ background: white; padding: 30px; border-radius: 12px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        .categories h2 {{ color: #2d5016; margin-bottom: 20px; text-align: center; }}
        .category-grid {{ 
            display: grid; 
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); 
            gap: 20px; 
        }}
        .category-card {{
            background: #f9f9f9;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            border: 2px solid transparent;
            cursor: pointer;
            transition: all 0.3s ease;
        }}
        .category-card:hover {{ 
            transform: translateY(-5px); 
            border-color: #8bc34a; 
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        }}
        .category-icon {{ font-size: 2.5em; margin-bottom: 15px; }}
        .category-card h3 {{ color: #2d5016; margin-bottom: 10px; }}
        .category-card p {{ color: #666; font-size: 0.9em; }}
        .footer {{ text-align: center; padding: 30px; color: #666; margin-top: 40px; }}
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1>🌾 Agriculture Advisory App</h1>
            <p class="greeting">👨‍🌾 Hello, Farmer! What would you like help with today?</p>
        </header>

        <main>
            <section class="quick-question">
                <h2>Ask a Quick Question</h2>
                <form action="/ask" method="post" class="question-form">
                    <div class="form-group">
                        <label for="farmer_name">Your Name:</label>
                        <input type="text" id="farmer_name" name="farmer_name" placeholder="Enter your name">
                    </div>
                    <div class="form-group">
                        <label for="question">Your Question:</label>
                        <textarea id="question" name="question" placeholder="Type your agriculture question here..." rows="3" required></textarea>
                    </div>
                    <div class="form-group">
                        <label for="category">Category (Optional):</label>
                        <select id="category" name="category">
                            <option value="">Auto-detect category</option>"""

    # Add category options
    for category in categories_data:
        html_content += f'<option value="{category["id"]}">{category["icon"]} {category["name"]}</option>'
    
    html_content += """
                        </select>
                    </div>
                    <button type="submit" class="ask-btn">Get Answer</button>
                </form>
            </section>

            <section class="categories">
                <h2>✅ Choose a category or ask a question</h2>
                <div class="category-grid">"""
    
    # Add category cards
    for category in categories_data:
        html_content += f"""
                    <div class="category-card">
                        <div class="category-icon">{category["icon"]}</div>
                        <h3>{category["name"]}</h3>
                        <p>{category["description"]}</p>
                    </div>"""
    
    html_content += """
                </div>
            </section>
        </main>

        <footer class="footer">
            <p>Built with ❤️ for farmers worldwide | 🌾 Agriculture Advisory App</p>
        </footer>
    </div>
</body>
</html>"""
    return html_content

@app.post("/ask", response_class=HTMLResponse)
async def ask_question_form(
    question: str = Form(...),
    category: Optional[str] = Form(None),
    farmer_name: Optional[str] = Form("Farmer")
):
    """Handle form submission and return answer"""
    try:
        # Get AI response using simple rule-based system
        answer = get_simple_answer(question, category)
        
        # Determine category if not provided
        if not category:
            question_lower = question.lower()
            for cat in categories_data:
                if any(keyword in question_lower for keyword in cat["id"].split()):
                    category = cat["name"]
                    break
            if not category:
                category = "General"
        else:
            # Find category name from ID
            for cat in categories_data:
                if cat["id"] == category:
                    category = cat["name"]
                    break
        
        html_response = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Answer - Agriculture Advisory App</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: Arial, sans-serif; 
            background: linear-gradient(135deg, #f1f8e9 0%, #e8f5e8 100%);
            padding: 20px;
            min-height: 100vh;
        }}
        .container {{ max-width: 1000px; margin: 0 auto; }}
        .header {{ 
            text-align: center; 
            margin-bottom: 40px; 
            background: white; 
            padding: 30px; 
            border-radius: 12px; 
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .header h1 {{ color: #2d5016; }}
        .header h1 a {{ color: inherit; text-decoration: none; }}
        .content {{ 
            background: white; 
            padding: 30px; 
            border-radius: 12px; 
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }}
        .question-display {{ 
            background: #f1f8e9; 
            padding: 20px; 
            border-radius: 8px; 
            margin-bottom: 30px;
            border-left: 5px solid #8bc34a;
        }}
        .question-text {{ font-size: 1.1em; margin-bottom: 10px; font-weight: 500; }}
        .category-badge {{ 
            display: inline-block; 
            background: #8bc34a; 
            color: white; 
            padding: 4px 12px; 
            border-radius: 15px; 
            font-size: 0.8em; 
            font-weight: 600; 
        }}
        .answer-display {{ 
            background: linear-gradient(135deg, #c8e6c9, #dcedc8); 
            padding: 25px; 
            border-radius: 8px; 
            border-left: 5px solid #4a7c59;
        }}
        .answer-text {{ 
            font-size: 1.1em; 
            line-height: 1.7; 
            color: #2e2e2e;
            white-space: pre-line;
        }}
        .back-actions {{ 
            text-align: center; 
            margin-top: 30px;
        }}
        .back-btn {{ 
            background: #4a7c59; 
            color: white; 
            text-decoration: none; 
            padding: 15px 25px; 
            border-radius: 8px; 
            font-weight: 600;
            display: inline-block;
        }}
        .back-btn:hover {{ background: #2d5016; }}
        .footer {{ text-align: center; padding: 30px; color: #666; }}
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1><a href="/">🌾 Agriculture Advisory App</a></h1>
            <p>Answer for {farmer_name}</p>
        </header>

        <main class="content">
            <section class="question-display">
                <h2>Your Question</h2>
                <p class="question-text">{question}</p>
                <span class="category-badge">{category}</span>
            </section>

            <section class="answer-display">
                <h2>🤖 AI Advisor Response</h2>
                <div class="answer-text">{answer}</div>
            </section>
            
            <div class="back-actions">
                <a href="/" class="back-btn">Ask Another Question</a>
            </div>
        </main>

        <footer class="footer">
            <p>Built with ❤️ for farmers worldwide | 🌾 Agriculture Advisory App</p>
        </footer>
    </div>
</body>
</html>"""
        return html_response
        
    except Exception as e:
        error_response = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Error - Agriculture Advisory App</title>
    <style>
        body {{ font-family: Arial, sans-serif; padding: 40px; text-align: center; }}
        .error {{ background: #ffebee; padding: 20px; border-radius: 8px; color: #c62828; }}
    </style>
</head>
<body>
    <div class="error">
        <h2>⚠️ Oops! Something went wrong</h2>
        <p>{str(e)}</p>
        <p>Please try again or contact support if the problem persists.</p>
        <a href="/">Back to Dashboard</a>
    </div>
</body>
</html>"""
        return error_response

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Agriculture Advisory App"}

@app.get("/categories")
async def get_categories():
    """Get all available categories"""
    return categories_data

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
