from typing import List, Dict, Optional
import json
import os

class KnowledgeBase:
    """Local knowledge base for agriculture information"""
    
    def __init__(self):
        """Initialize knowledge base with agricultural data"""
        self.data_dir = "data"
        self.categories_data = self._load_categories_data()
        self.faq_data = self._load_faq_data()
    
    def _load_categories_data(self) -> Dict:
        """Load category-specific information"""
        return {
            "weather": {
                "keywords": ["weather", "rain", "climate", "temperature", "season", "forecast"],
                "context": """
                Weather planning is crucial for successful farming. Consider:
                - Seasonal crop planning based on rainfall patterns
                - Temperature requirements for different crops
                - Frost protection measures
                - Monsoon preparation and water harvesting
                """
            },
            "crop": {
                "keywords": ["crop", "plant", "seed", "harvest", "sow", "variety", "rotation"],
                "context": """
                Crop planning involves:
                - Soil suitability for specific crops
                - Market demand and profitability
                - Seasonal considerations
                - Crop rotation for soil health
                - High-yielding varieties selection
                """
            },
            "soil": {
                "keywords": ["soil", "fertilizer", "nutrient", "organic", "compost", "pH", "health"],
                "context": """
                Soil management includes:
                - Regular soil testing for pH and nutrients
                - Organic matter addition through compost
                - Balanced fertilizer application
                - Micronutrient supplementation
                - Soil conservation practices
                """
            },
            "pest": {
                "keywords": ["pest", "disease", "insect", "fungal", "yellow", "damage", "control"],
                "context": """
                Integrated Pest Management (IPM) approach:
                - Early identification of pests and diseases
                - Biological control methods
                - Organic pesticide alternatives
                - Preventive measures and crop hygiene
                - Resistance management strategies
                """
            },
            "irrigation": {
                "keywords": ["water", "irrigation", "drip", "sprinkler", "pump", "scheduling"],
                "context": """
                Efficient water management:
                - Drip irrigation for water conservation
                - Proper scheduling based on crop needs
                - Mulching to reduce evaporation
                - Water quality considerations
                - Rainwater harvesting techniques
                """
            },
            "market": {
                "keywords": ["price", "market", "sell", "rate", "mandi", "buyer", "profit"],
                "context": """
                Market intelligence and selling:
                - Current market rates and trends
                - Direct marketing opportunities
                - Value addition possibilities
                - Storage and post-harvest handling
                - Contract farming options
                """
            },
            "machinery": {
                "keywords": ["tractor", "equipment", "machinery", "tool", "rent", "implement"],
                "context": """
                Farm mechanization:
                - Appropriate machinery for farm size
                - Cost-benefit analysis of ownership vs rental
                - Maintenance and operational efficiency
                - Custom hiring services
                - Safety considerations
                """
            },
            "schemes": {
                "keywords": ["scheme", "subsidy", "government", "insurance", "benefit", "loan"],
                "context": """
                Government support schemes:
                - Crop insurance and risk management
                - Input subsidies and support
                - Credit facilities and loans
                - Technology adoption incentives
                - Market linkage programs
                """
            }
        }
    
    def _load_faq_data(self) -> List[Dict]:
        """Load frequently asked questions"""
        return [
            {
                "category": "weather",
                "question": "When is the best time to sow crops?",
                "answer": "The best sowing time depends on your region and crop type. Generally, kharif crops are sown with the onset of monsoon (June-July), and rabi crops are sown in winter (October-December)."
            },
            {
                "category": "crop",
                "question": "Which crop is most profitable?",
                "answer": "Profitability depends on local market demand, soil conditions, and climate. High-value crops like vegetables, fruits, and spices often provide better returns, but require more investment and care."
            },
            {
                "category": "soil",
                "question": "How often should I test my soil?",
                "answer": "Soil testing should be done annually or before each cropping season. This helps monitor nutrient levels and pH changes, allowing for appropriate fertilizer adjustments."
            },
            {
                "category": "pest",
                "question": "What are organic pest control methods?",
                "answer": "Organic methods include: neem oil sprays, beneficial insects, companion planting, crop rotation, proper sanitation, and bio-pesticides like Bt (Bacillus thuringiensis)."
            },
            {
                "category": "irrigation",
                "question": "How much water does my crop need?",
                "answer": "Water requirements vary by crop and growth stage. Generally, vegetables need 1-2 inches per week, cereals need 20-24 inches per season, and tree crops need deep, less frequent watering."
            }
        ]
    
    def get_context_for_question(self, question: str, category: Optional[str] = None) -> str:
        """Get relevant context for a question"""
        if category and category in self.categories_data:
            return self.categories_data[category]["context"]
        
        # Try to determine category from question keywords
        question_lower = question.lower()
        for cat_name, cat_data in self.categories_data.items():
            if any(keyword in question_lower for keyword in cat_data["keywords"]):
                return cat_data["context"]
        
        return "General agricultural best practices should be followed."
    
    def get_related_questions(self, question: str, category: Optional[str] = None) -> List[str]:
        """Get related questions based on category or content"""
        related = []
        
        if category:
            # Get questions from the same category
            category_questions = [
                faq["question"] for faq in self.faq_data 
                if faq["category"] == category
            ]
            related.extend(category_questions[:3])  # Limit to 3 questions
        
        # If not enough related questions, add some general ones
        if len(related) < 3:
            general_questions = [
                "What's the best time to plant this season?",
                "How can I improve my crop yield?",
                "What government schemes are available for farmers?"
            ]
            related.extend(general_questions)
        
        return related[:3]  # Return maximum 3 related questions
    
    def search_faq(self, query: str) -> List[Dict]:
        """Search FAQ database for relevant answers"""
        query_lower = query.lower()
        results = []
        
        for faq in self.faq_data:
            if any(word in faq["question"].lower() or word in faq["answer"].lower() 
                   for word in query_lower.split()):
                results.append(faq)
        
        return results[:5]  # Return top 5 matches
