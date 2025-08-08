from typing import List, Dict

class CategoryService:
    """Service for managing agriculture advisory categories"""
    
    def __init__(self):
        """Initialize category service with predefined categories"""
        self.categories = [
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
    
    def get_all_categories(self) -> List[Dict]:
        """Get all available categories"""
        return self.categories
    
    def get_category_by_id(self, category_id: str) -> Dict:
        """Get specific category by ID"""
        for category in self.categories:
            if category["id"] == category_id:
                return category
        return None
    
    def get_category_questions(self, category_id: str) -> List[str]:
        """Get example questions for a specific category"""
        category = self.get_category_by_id(category_id)
        if category:
            return category["example_questions"]
        return []
    
    def search_categories(self, query: str) -> List[Dict]:
        """Search categories based on query"""
        query_lower = query.lower()
        matching_categories = []
        
        for category in self.categories:
            # Check if query matches category name or description
            if (query_lower in category["name"].lower() or 
                query_lower in category["description"].lower()):
                matching_categories.append(category)
        
        return matching_categories
