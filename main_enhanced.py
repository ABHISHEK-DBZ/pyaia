"""
Enhanced Agriculture Advisory App with Authentication, Database, and AI Integration
"""
from fastapi import FastAPI, Request, Form, Depends, HTTPException, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Optional, List
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import our modules
from database import get_db, Question, FarmerProfile, create_tables
from enhanced_ai_service import ai_service
from auth import create_access_token, verify_token, get_password_hash, verify_password

# Initialize FastAPI app
app = FastAPI(
    title="🌾 Enhanced Agriculture Advisory App",
    description="AI-powered Q&A system for farmers with authentication and database",
    version="2.0.0"
)

# Security
security = HTTPBearer()

# Enhanced categories data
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

def get_farmer_profile(farmer_name: str, db: Session) -> Optional[FarmerProfile]:
    """Get farmer profile from database"""
    return db.query(FarmerProfile).filter(FarmerProfile.name == farmer_name).first()

@app.on_event("startup")
async def startup_event():
    """Create database tables on startup"""
    create_tables()

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    """Enhanced HTML dashboard with modern design"""
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🌾 Enhanced Agriculture Advisory App</title>
    <style>
        :root {{
            --primary-green: #2d5016;
            --secondary-green: #4a7c59;
            --accent-green: #8bc34a;
            --light-green: #f1f8e9;
            --success-green: #4caf50;
            --warning-orange: #ff9800;
            --error-red: #f44336;
            --text-dark: #2e2e2e;
            --text-light: #666;
            --white: #ffffff;
            --shadow: 0 4px 20px rgba(0,0,0,0.1);
        }}
        
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        
        body {{ 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, var(--light-green) 0%, #e8f5e8 50%, #c8e6c9 100%);
            min-height: 100vh;
            line-height: 1.6;
        }}
        
        .container {{ max-width: 1400px; margin: 0 auto; padding: 20px; }}
        
        .header {{ 
            text-align: center; 
            margin-bottom: 40px; 
            background: var(--white); 
            padding: 40px; 
            border-radius: 20px; 
            box-shadow: var(--shadow);
            position: relative;
            overflow: hidden;
        }}
        
        .header::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 5px;
            background: linear-gradient(90deg, var(--accent-green), var(--secondary-green), var(--primary-green));
        }}
        
        .header h1 {{ 
            color: var(--primary-green); 
            font-size: 3em; 
            margin-bottom: 15px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }}
        
        .greeting {{ 
            color: var(--secondary-green); 
            font-size: 1.3em; 
            font-weight: 500;
        }}
        
        .stats-bar {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}
        
        .stat-card {{
            background: var(--white);
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            box-shadow: var(--shadow);
            transition: transform 0.3s ease;
        }}
        
        .stat-card:hover {{ transform: translateY(-5px); }}
        
        .stat-number {{ 
            font-size: 2.5em; 
            font-weight: bold; 
            color: var(--accent-green); 
            display: block; 
        }}
        
        .stat-label {{ 
            color: var(--text-light); 
            font-size: 0.9em; 
            text-transform: uppercase; 
            letter-spacing: 1px; 
        }}
        
        .main-content {{
            display: grid;
            grid-template-columns: 1fr 400px;
            gap: 30px;
            margin-bottom: 40px;
        }}
        
        @media (max-width: 1200px) {{
            .main-content {{ grid-template-columns: 1fr; }}
        }}
        
        .quick-question {{ 
            background: var(--white); 
            padding: 35px; 
            border-radius: 20px; 
            box-shadow: var(--shadow);
        }}
        
        .quick-question h2 {{
            color: var(--primary-green);
            margin-bottom: 25px;
            font-size: 1.8em;
        }}
        
        .question-form {{ display: flex; flex-direction: column; gap: 25px; }}
        
        .form-group {{ display: flex; flex-direction: column; gap: 10px; }}
        
        .form-group label {{ 
            font-weight: 600; 
            color: var(--text-dark); 
            font-size: 1.1em;
        }}
        
        .form-group input, .form-group textarea, .form-group select {{
            padding: 15px 20px;
            border: 2px solid #e0e0e0;
            border-radius: 12px;
            font-size: 16px;
            transition: border-color 0.3s ease, box-shadow 0.3s ease;
            font-family: inherit;
        }}
        
        .form-group input:focus, .form-group textarea:focus, .form-group select:focus {{
            outline: none;
            border-color: var(--accent-green);
            box-shadow: 0 0 0 3px rgba(139, 195, 74, 0.2);
        }}
        
        .ask-btn {{
            background: linear-gradient(135deg, var(--accent-green), var(--secondary-green));
            color: var(--white);
            border: none;
            padding: 18px 35px;
            border-radius: 12px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .ask-btn:hover {{ 
            transform: translateY(-3px); 
            box-shadow: 0 8px 25px rgba(139, 195, 74, 0.4);
        }}
        
        .sidebar {{
            display: flex;
            flex-direction: column;
            gap: 20px;
        }}
        
        .quick-tips {{
            background: var(--white);
            padding: 25px;
            border-radius: 15px;
            box-shadow: var(--shadow);
        }}
        
        .quick-tips h3 {{
            color: var(--primary-green);
            margin-bottom: 15px;
            font-size: 1.4em;
        }}
        
        .tip {{
            padding: 10px 0;
            border-bottom: 1px solid #f0f0f0;
        }}
        
        .tip:last-child {{ border-bottom: none; }}
        
        .tip-icon {{ 
            color: var(--accent-green); 
            margin-right: 10px; 
            font-weight: bold; 
        }}
        
        .categories {{ 
            background: var(--white); 
            padding: 40px; 
            border-radius: 20px; 
            box-shadow: var(--shadow); 
        }}
        
        .categories h2 {{ 
            color: var(--primary-green); 
            margin-bottom: 30px; 
            text-align: center; 
            font-size: 2.2em;
        }}
        
        .category-grid {{ 
            display: grid; 
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); 
            gap: 25px; 
        }}
        
        .category-card {{
            background: linear-gradient(135deg, #f9f9f9, #f5f5f5);
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            border: 2px solid transparent;
            cursor: pointer;
            transition: all 0.4s ease;
            position: relative;
            overflow: hidden;
        }}
        
        .category-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(139, 195, 74, 0.1), transparent);
            transition: left 0.5s ease;
        }}
        
        .category-card:hover::before {{ left: 100%; }}
        
        .category-card:hover {{ 
            transform: translateY(-8px) scale(1.02); 
            border-color: var(--accent-green); 
            box-shadow: 0 15px 40px rgba(139, 195, 74, 0.3);
        }}
        
        .category-icon {{ 
            font-size: 3em; 
            margin-bottom: 20px; 
            display: block;
            transition: transform 0.3s ease;
        }}
        
        .category-card:hover .category-icon {{ transform: scale(1.2) rotate(5deg); }}
        
        .category-card h3 {{ 
            color: var(--primary-green); 
            margin-bottom: 15px; 
            font-size: 1.3em;
        }}
        
        .category-card p {{ 
            color: var(--text-light); 
            font-size: 0.95em; 
            line-height: 1.5;
        }}
        
        .footer {{ 
            text-align: center; 
            padding: 40px; 
            color: var(--text-light); 
            margin-top: 50px; 
            background: var(--white);
            border-radius: 20px;
            box-shadow: var(--shadow);
        }}
        
        .footer-links {{
            margin-top: 20px;
        }}
        
        .footer-links a {{
            color: var(--secondary-green);
            text-decoration: none;
            margin: 0 15px;
            font-weight: 500;
        }}
        
        .footer-links a:hover {{
            color: var(--accent-green);
        }}
        
        .ai-badge {{
            background: linear-gradient(135deg, var(--accent-green), var(--success-green));
            color: var(--white);
            padding: 8px 15px;
            border-radius: 20px;
            font-size: 0.9em;
            display: inline-block;
            margin-top: 15px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1>🌾 Enhanced Agriculture Advisory</h1>
            <p class="greeting">🤖 AI-Powered Farming Solutions for Modern Agriculture</p>
            <div class="ai-badge">✨ Enhanced with AI & Database</div>
        </header>

        <div class="stats-bar">
            <div class="stat-card">
                <span class="stat-number">24/7</span>
                <span class="stat-label">Available</span>
            </div>
            <div class="stat-card">
                <span class="stat-number">8</span>
                <span class="stat-label">Categories</span>
            </div>
            <div class="stat-card">
                <span class="stat-number">AI</span>
                <span class="stat-label">Powered</span>
            </div>
            <div class="stat-card">
                <span class="stat-number">Free</span>
                <span class="stat-label">Service</span>
            </div>
        </div>

        <div class="main-content">
            <section class="quick-question">
                <h2>🤔 Ask Your Agricultural Question</h2>
                <form action="/ask" method="post" class="question-form">
                    <div class="form-group">
                        <label for="farmer_name">👨‍🌾 Your Name:</label>
                        <input type="text" id="farmer_name" name="farmer_name" placeholder="Enter your name (e.g., Ram Kumar)">
                    </div>
                    
                    <div class="form-group">
                        <label for="location">📍 Location (Optional):</label>
                        <input type="text" id="location" name="location" placeholder="City, State (e.g., Pune, Maharashtra)">
                    </div>
                    
                    <div class="form-group">
                        <label for="farm_size">🏞️ Farm Size (Optional):</label>
                        <select id="farm_size" name="farm_size">
                            <option value="">Select farm size</option>
                            <option value="Small (0-2 acres)">Small (0-2 acres)</option>
                            <option value="Medium (2-10 acres)">Medium (2-10 acres)</option>
                            <option value="Large (10+ acres)">Large (10+ acres)</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="question">❓ Your Question:</label>
                        <textarea id="question" name="question" placeholder="Ask anything about farming, crops, soil, weather, markets, government schemes..." rows="4" required></textarea>
                    </div>
                    
                    <div class="form-group">
                        <label for="category">📂 Category (Optional):</label>
                        <select id="category" name="category">
                            <option value="">🔍 Auto-detect category</option>"""

    # Add category options
    for category in categories_data:
        html_content += f'<option value="{category["id"]}">{category["icon"]} {category["name"]}</option>'
    
    html_content += """
                        </select>
                    </div>
                    <button type="submit" class="ask-btn">🚀 Get AI Answer</button>
                </form>
            </section>
            
            <div class="sidebar">
                <div class="quick-tips">
                    <h3>💡 Quick Tips</h3>
                    <div class="tip">
                        <span class="tip-icon">🌱</span>
                        Get personalized advice by sharing your location and farm details
                    </div>
                    <div class="tip">
                        <span class="tip-icon">📱</span>
                        Save important answers for future reference
                    </div>
                    <div class="tip">
                        <span class="tip-icon">🤝</span>
                        Join farmer communities for peer support
                    </div>
                    <div class="tip">
                        <span class="tip-icon">📞</span>
                        Emergency: Call 1800-180-1551 (Kisan Call Center)
                    </div>
                </div>
            </div>
        </div>

        <section class="categories">
            <h2>🎯 Specialized Advisory Categories</h2>
            <div class="category-grid">"""
    
    # Add category cards
    for category in categories_data:
        html_content += f"""
                <div class="category-card" onclick="selectCategory('{category["id"]}')">
                    <div class="category-icon">{category["icon"]}</div>
                    <h3>{category["name"]}</h3>
                    <p>{category["description"]}</p>
                </div>"""
    
    html_content += """
            </div>
        </section>

        <footer class="footer">
            <p>🌾 Built with ❤️ for farmers worldwide</p>
            <div class="footer-links">
                <a href="/health">System Status</a>
                <a href="/api/categories">API Documentation</a>
                <a href="/history">Question History</a>
            </div>
            <p style="margin-top: 15px; font-size: 0.9em;">
                Enhanced Agriculture Advisory App v2.0 | Empowering Farmers with AI Technology
            </p>
        </footer>
    </div>
    
    <script>
        function selectCategory(categoryId) {
            document.getElementById('category').value = categoryId;
            document.getElementById('question').focus();
        }
        
        // Auto-save form data
        const form = document.querySelector('.question-form');
        const inputs = form.querySelectorAll('input, textarea, select');
        
        inputs.forEach(input => {
            input.addEventListener('input', () => {
                localStorage.setItem(input.name, input.value);
            });
            
            // Restore saved data
            const saved = localStorage.getItem(input.name);
            if (saved && input.name !== 'question') {
                input.value = saved;
            }
        });
        
        // Clear form data on submit
        form.addEventListener('submit', () => {
            localStorage.clear();
        });
    </script>
</body>
</html>"""
    return html_content

@app.post("/ask", response_class=HTMLResponse)
async def ask_question_enhanced(
    question: str = Form(...),
    farmer_name: str = Form("Farmer"),
    location: Optional[str] = Form(None),
    farm_size: Optional[str] = Form(None),
    category: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Enhanced question handling with database storage and AI"""
    try:
        # Get or create farmer profile
        farmer_profile = get_farmer_profile(farmer_name, db)
        if not farmer_profile and farmer_name != "Farmer":
            farmer_profile = FarmerProfile(
                name=farmer_name,
                location=location,
                farm_size=farm_size
            )
            db.add(farmer_profile)
            db.commit()
        
        # Build farmer context for AI
        farmer_context = {}
        if farmer_profile:
            farmer_context = {
                "location": farmer_profile.location or location,
                "farm_size": farmer_profile.farm_size or farm_size,
                "primary_crops": farmer_profile.primary_crops
            }
        elif location or farm_size:
            farmer_context = {
                "location": location,
                "farm_size": farm_size
            }
        
        # Get enhanced AI answer
        answer = ai_service.get_enhanced_answer(question, category, farmer_context)
        
        # Determine category if not provided
        detected_category = "General"
        if category:
            for cat in categories_data:
                if cat["id"] == category:
                    detected_category = cat["name"]
                    break
        else:
            # Simple category detection
            question_lower = question.lower()
            for cat in categories_data:
                if cat["id"] in question_lower or any(keyword in question_lower for keyword in cat["id"].split()):
                    detected_category = cat["name"]
                    break
        
        # Save question to database
        question_record = Question(
            farmer_name=farmer_name,
            question_text=question,
            category=detected_category,
            answer_text=answer
        )
        db.add(question_record)
        db.commit()
        
        # Generate enhanced response HTML
        html_response = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🤖 AI Answer - Agriculture Advisory</title>
    <style>
        :root {{
            --primary-green: #2d5016;
            --secondary-green: #4a7c59;
            --accent-green: #8bc34a;
            --light-green: #f1f8e9;
            --success-green: #4caf50;
            --text-dark: #2e2e2e;
            --text-light: #666;
            --white: #ffffff;
            --shadow: 0 4px 20px rgba(0,0,0,0.1);
        }}
        
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        
        body {{ 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, var(--light-green) 0%, #e8f5e8 50%, #c8e6c9 100%);
            min-height: 100vh;
            line-height: 1.6;
            padding: 20px;
        }}
        
        .container {{ max-width: 1200px; margin: 0 auto; }}
        
        .header {{ 
            text-align: center; 
            margin-bottom: 40px; 
            background: var(--white); 
            padding: 30px; 
            border-radius: 20px; 
            box-shadow: var(--shadow);
        }}
        
        .header h1 {{ color: var(--primary-green); font-size: 2.5em; }}
        .header h1 a {{ color: inherit; text-decoration: none; }}
        .header p {{ color: var(--secondary-green); margin-top: 10px; font-size: 1.2em; }}
        
        .content {{ 
            background: var(--white); 
            padding: 40px; 
            border-radius: 20px; 
            box-shadow: var(--shadow);
            margin-bottom: 30px;
        }}
        
        .question-display {{ 
            background: linear-gradient(135deg, var(--light-green), #e8f5e8); 
            padding: 30px; 
            border-radius: 15px; 
            margin-bottom: 40px;
            border-left: 6px solid var(--accent-green);
        }}
        
        .question-meta {{
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
            margin-bottom: 20px;
            font-size: 0.9em;
        }}
        
        .meta-item {{
            background: var(--white);
            padding: 8px 15px;
            border-radius: 20px;
            color: var(--text-dark);
            font-weight: 500;
        }}
        
        .question-text {{ 
            font-size: 1.3em; 
            margin-bottom: 20px; 
            font-weight: 500; 
            color: var(--text-dark);
            line-height: 1.5;
        }}
        
        .category-badge {{ 
            display: inline-block; 
            background: linear-gradient(135deg, var(--accent-green), var(--success-green)); 
            color: var(--white); 
            padding: 10px 20px; 
            border-radius: 25px; 
            font-size: 0.9em; 
            font-weight: 600; 
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .answer-display {{ 
            background: linear-gradient(135deg, #c8e6c9, #dcedc8); 
            padding: 35px; 
            border-radius: 15px; 
            border-left: 6px solid var(--secondary-green);
            margin-bottom: 40px;
        }}
        
        .answer-header {{
            display: flex;
            align-items: center;
            margin-bottom: 25px;
        }}
        
        .ai-badge {{
            background: linear-gradient(135deg, var(--secondary-green), var(--primary-green));
            color: var(--white);
            padding: 8px 15px;
            border-radius: 20px;
            font-size: 0.85em;
            margin-left: 15px;
        }}
        
        .answer-text {{ 
            font-size: 1.1em; 
            line-height: 1.8; 
            color: var(--text-dark);
            white-space: pre-line;
        }}
        
        .answer-text h2 {{ 
            color: var(--primary-green); 
            margin: 25px 0 15px 0; 
            font-size: 1.3em;
        }}
        
        .answer-text ul {{ 
            margin: 15px 0; 
            padding-left: 20px; 
        }}
        
        .answer-text li {{ 
            margin: 8px 0; 
        }}
        
        .feedback-section {{
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 30px;
            text-align: center;
        }}
        
        .feedback-buttons {{
            display: flex;
            justify-content: center;
            gap: 15px;
            margin-top: 15px;
        }}
        
        .feedback-btn {{
            padding: 12px 25px;
            border: none;
            border-radius: 25px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
        }}
        
        .helpful-btn {{
            background: var(--success-green);
            color: var(--white);
        }}
        
        .not-helpful-btn {{
            background: #ff5722;
            color: var(--white);
        }}
        
        .feedback-btn:hover {{ transform: translateY(-2px); }}
        
        .actions {{ 
            display: flex;
            justify-content: center;
            gap: 20px;
            flex-wrap: wrap;
        }}
        
        .action-btn {{ 
            background: var(--secondary-green); 
            color: var(--white); 
            text-decoration: none; 
            padding: 15px 30px; 
            border-radius: 12px; 
            font-weight: 600;
            display: inline-block;
            transition: all 0.3s ease;
            text-align: center;
        }}
        
        .action-btn:hover {{ 
            background: var(--primary-green); 
            transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(74, 124, 89, 0.4);
        }}
        
        .primary-btn {{
            background: linear-gradient(135deg, var(--accent-green), var(--success-green));
        }}
        
        .footer {{ 
            text-align: center; 
            padding: 30px; 
            color: var(--text-light);
            background: var(--white);
            border-radius: 15px;
            box-shadow: var(--shadow);
        }}
        
        @media (max-width: 768px) {{
            .question-meta {{ flex-direction: column; }}
            .actions {{ flex-direction: column; }}
            .feedback-buttons {{ flex-direction: column; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1><a href="/">🌾 Agriculture Advisory</a></h1>
            <p>🤖 AI-Powered Answer for {farmer_name}</p>
        </header>

        <main class="content">
            <section class="question-display">
                <div class="question-meta">
                    <div class="meta-item">👨‍🌾 {farmer_name}</div>
                    {"<div class='meta-item'>📍 " + location + "</div>" if location else ""}
                    {"<div class='meta-item'>🏞️ " + farm_size + "</div>" if farm_size else ""}
                    <div class="meta-item">🕒 {datetime.now().strftime('%Y-%m-%d %H:%M')}</div>
                </div>
                <h2>Your Question</h2>
                <p class="question-text">{question}</p>
                <span class="category-badge">📂 {detected_category}</span>
            </section>

            <section class="answer-display">
                <div class="answer-header">
                    <h2>🤖 AI Agricultural Advisor Response</h2>
                    <div class="ai-badge">✨ Enhanced AI</div>
                </div>
                <div class="answer-text">{answer}</div>
            </section>
            
            <section class="feedback-section">
                <h3>Was this answer helpful?</h3>
                <p style="color: var(--text-light); margin-top: 5px;">Your feedback helps us improve our AI responses</p>
                <div class="feedback-buttons">
                    <button class="feedback-btn helpful-btn" onclick="submitFeedback('{question_record.id}', true)">
                        👍 Yes, Helpful
                    </button>
                    <button class="feedback-btn not-helpful-btn" onclick="submitFeedback('{question_record.id}', false)">
                        👎 Not Helpful
                    </button>
                </div>
            </section>
            
            <div class="actions">
                <a href="/" class="action-btn primary-btn">🆕 Ask Another Question</a>
                <a href="/history" class="action-btn">📚 View History</a>
                <a href="/categories" class="action-btn">📂 Browse Categories</a>
            </div>
        </main>

        <footer class="footer">
            <p>🌾 Enhanced Agriculture Advisory App | Powered by AI Technology</p>
            <p style="margin-top: 10px; font-size: 0.9em;">
                For emergency agricultural support: 📞 1800-180-1551 (Kisan Call Center)
            </p>
        </footer>
    </div>
    
    <script>
        async function submitFeedback(questionId, isHelpful) {{
            try {{
                const response = await fetch('/feedback', {{
                    method: 'POST',
                    headers: {{
                        'Content-Type': 'application/json',
                    }},
                    body: JSON.stringify({{
                        question_id: questionId,
                        is_helpful: isHelpful
                    }})
                }});
                
                if (response.ok) {{
                    const feedbackSection = document.querySelector('.feedback-section');
                    feedbackSection.innerHTML = `
                        <h3>✅ Thank you for your feedback!</h3>
                        <p style="color: var(--success-green); margin-top: 10px;">
                            Your response helps us improve our AI agricultural advisor
                        </p>
                    `;
                }}
            }} catch (error) {{
                console.error('Error submitting feedback:', error);
            }}
        }}
    </script>
</body>
</html>"""
        return html_response
        
    except Exception as e:
        print(f"Error processing question: {e}")
        return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Error - Agriculture Advisory App</title>
    <style>
        body {{ font-family: Arial, sans-serif; padding: 40px; text-align: center; background: #f1f8e9; }}
        .error {{ background: #ffebee; padding: 30px; border-radius: 15px; color: #c62828; max-width: 600px; margin: 0 auto; }}
        .error h2 {{ color: #d32f2f; margin-bottom: 20px; }}
        .back-btn {{ 
            background: #4a7c59; color: white; text-decoration: none; 
            padding: 15px 25px; border-radius: 8px; margin-top: 20px; display: inline-block; 
        }}
    </style>
</head>
<body>
    <div class="error">
        <h2>⚠️ Oops! Something went wrong</h2>
        <p>We encountered an error while processing your question. Please try again.</p>
        <p><strong>Error details:</strong> {str(e)}</p>
        <a href="/" class="back-btn">🏠 Back to Dashboard</a>
    </div>
</body>
</html>"""

@app.post("/feedback")
async def submit_feedback(
    request: Request,
    db: Session = Depends(get_db)
):
    """Handle feedback submission"""
    try:
        data = await request.json()
        question_id = data.get("question_id")
        is_helpful = data.get("is_helpful")
        
        question = db.query(Question).filter(Question.id == question_id).first()
        if question:
            question.is_helpful = is_helpful
            db.commit()
            
        return {"status": "success", "message": "Feedback recorded"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/history", response_class=HTMLResponse)
async def question_history(db: Session = Depends(get_db)):
    """Display recent questions and answers"""
    recent_questions = db.query(Question).order_by(Question.created_at.desc()).limit(20).all()
    
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Question History - Agriculture Advisory</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #f1f8e9 0%, #e8f5e8 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        .header {{ 
            background: white; padding: 30px; border-radius: 15px; 
            text-align: center; margin-bottom: 30px; box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }}
        .header h1 {{ color: #2d5016; }}
        .header h1 a {{ color: inherit; text-decoration: none; }}
        .question-card {{ 
            background: white; padding: 25px; border-radius: 15px; 
            margin-bottom: 20px; box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }}
        .question-card:hover {{ transform: translateY(-2px); }}
        .question-meta {{ 
            display: flex; gap: 15px; margin-bottom: 15px; 
            font-size: 0.9em; color: #666; flex-wrap: wrap;
        }}
        .meta-item {{ 
            background: #f1f8e9; padding: 5px 12px; 
            border-radius: 15px; font-weight: 500;
        }}
        .question-text {{ 
            font-size: 1.1em; margin-bottom: 15px; 
            color: #2e2e2e; font-weight: 500;
        }}
        .answer-preview {{ 
            color: #4a7c59; font-size: 0.95em; 
            line-height: 1.5; margin-top: 15px;
            padding: 15px; background: #f8f9fa; border-radius: 8px;
        }}
        .back-btn {{ 
            background: #4a7c59; color: white; text-decoration: none; 
            padding: 15px 25px; border-radius: 12px; font-weight: 600;
            display: inline-block; margin-bottom: 20px;
        }}
        .back-btn:hover {{ background: #2d5016; }}
        .empty-state {{ 
            text-align: center; padding: 60px; color: #666;
            background: white; border-radius: 15px;
        }}
        .feedback-indicator {{ 
            margin-left: 10px; font-size: 0.8em; 
            padding: 3px 8px; border-radius: 10px;
        }}
        .helpful {{ background: #c8e6c9; color: #2e7d32; }}
        .not-helpful {{ background: #ffcdd2; color: #c62828; }}
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1><a href="/">🌾 Agriculture Advisory</a></h1>
            <h2>📚 Recent Questions & Answers</h2>
        </header>
        
        <a href="/" class="back-btn">🏠 Back to Dashboard</a>
        
        <main>"""
    
    if recent_questions:
        for q in recent_questions:
            feedback_indicator = ""
            if q.is_helpful is True:
                feedback_indicator = '<span class="feedback-indicator helpful">👍 Helpful</span>'
            elif q.is_helpful is False:
                feedback_indicator = '<span class="feedback-indicator not-helpful">👎 Not Helpful</span>'
            
            # Truncate answer for preview
            answer_preview = q.answer_text[:300] + "..." if len(q.answer_text) > 300 else q.answer_text
            
            html_content += f"""
            <div class="question-card">
                <div class="question-meta">
                    <span class="meta-item">👨‍🌾 {q.farmer_name}</span>
                    <span class="meta-item">📂 {q.category}</span>
                    <span class="meta-item">🕒 {q.created_at.strftime('%Y-%m-%d %H:%M')}</span>
                    {feedback_indicator}
                </div>
                <div class="question-text">{q.question_text}</div>
                <div class="answer-preview">{answer_preview}</div>
            </div>"""
    else:
        html_content += """
            <div class="empty-state">
                <h3>🤔 No questions asked yet</h3>
                <p>Be the first to ask an agricultural question!</p>
                <a href="/" style="color: #4a7c59; text-decoration: none; font-weight: 600;">Ask a Question</a>
            </div>"""
    
    html_content += """
        </main>
    </div>
</body>
</html>"""
    return html_content

@app.get("/health")
async def health_check():
    """Enhanced health check endpoint"""
    return {
        "status": "healthy", 
        "service": "Enhanced Agriculture Advisory App",
        "version": "2.0.0",
        "features": ["AI-powered responses", "Database storage", "User profiles", "Question history"],
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/categories")
async def get_categories_api():
    """API endpoint to get all available categories"""
    return {
        "categories": categories_data,
        "total_categories": len(categories_data)
    }

@app.get("/api/stats")
async def get_stats(db: Session = Depends(get_db)):
    """Get application statistics"""
    total_questions = db.query(Question).count()
    total_farmers = db.query(FarmerProfile).count()
    helpful_feedback = db.query(Question).filter(Question.is_helpful == True).count()
    
    return {
        "total_questions": total_questions,
        "total_farmers": total_farmers,
        "helpful_answers": helpful_feedback,
        "categories": len(categories_data)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main_enhanced:app",
        host=os.getenv("APP_HOST", "0.0.0.0"),
        port=int(os.getenv("APP_PORT", 8000)),
        reload=True
    )
