# 🌾 Agriculture Advisory App - AI-Powered Farmer Q&A System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An intelligent agriculture advisory system that provides **detailed, actionable answers** to farmers' questions across 8 comprehensive agricultural categories. Built with FastAPI and enhanced with professional-grade agricultural knowledge.

## 🚀 Live Demo
- **Local**: `http://localhost:8000` (after setup)
- **Features**: Professional agricultural guidance with specific costs, measurements, and actionable steps

## ✨ Key Features

### 🎯 **Comprehensive Agricultural Coverage**
1. **🌦️ Weather & Climate** - IMD apps, monsoon planning, emergency actions
2. **🌱 Crop Planning** - Kharif/Rabi cycles, water needs, ROI calculations
3. **🧪 Soil & Fertilizer** - NPK schedules, pH management, micronutrients
4. **🐛 Pest Management** - Organic solutions, biological control, expert helplines
5. **💧 Irrigation Systems** - Drip/sprinkler costs, scheduling, maintenance
6. **💰 Market Intelligence** - Live pricing, selling strategies, value addition
7. **🚜 Machinery Guide** - Size recommendations, cost analysis, financing
8. **🏛️ Government Schemes** - 2025 subsidies, application processes, helplines

### 💡 **Professional-Grade Answers**
- **Specific Costs**: Exact price ranges (₹25,000-40,000 for drip irrigation)
- **Precise Measurements**: Detailed ratios (5ml neem oil per liter water)
- **App Recommendations**: Plantix, Meghdoot, eNAM, Kisan Rath
- **Expert Contacts**: Helpline numbers (1551 Kisan Call Centre)
- **Step-by-Step Guides**: Complete procedures for implementation
- **Seasonal Calendars**: Timing for planting, harvesting, selling

## Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Environment Variables**
   Create a `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

3. **Run the Application**
   ```bash
   uvicorn main:app --reload
   ```

4. **Access the App**
   Open your browser to `http://localhost:8000`

## API Endpoints

- `GET /` - Main dashboard
- `POST /ask` - Submit questions and get AI responses
- `GET /categories` - List all available categories
- `GET /categories/{category_id}/questions` - Get example questions for a category

## Project Structure

```
agriculture-advisory-app/
├── main.py                 # FastAPI application entry point
├── models/                 # Data models and database schemas
├── services/              # Business logic and AI integration
├── static/                # CSS, JavaScript, images
├── templates/             # HTML templates
├── data/                  # Agricultural knowledge base
├── requirements.txt       # Python dependencies
└── .env                  # Environment variables (create this)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License - Feel free to use and modify for your agricultural projects!

---

**Built with ❤️ for farmers worldwide** 🌾
