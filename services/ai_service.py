import os
import openai
from typing import Optional
from .knowledge_base import KnowledgeBase

class AIService:
    """AI service for generating agriculture-related answers"""
    
    def __init__(self):
        """Initialize AI service with OpenAI API"""
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.knowledge_base = KnowledgeBase()
        
        # Agriculture context for AI responses
        self.agriculture_context = """
        You are an expert agriculture advisor helping farmers with practical, actionable advice.
        Focus on:
        - Seasonal farming practices
        - Cost-effective solutions
        - Sustainable agriculture methods
        - Regional considerations
        - Both traditional and modern techniques
        - Safety and environmental concerns
        
        Always provide specific, practical advice that farmers can implement.
        """
    
    async def get_answer(self, question: str, category: Optional[str] = None, farmer_name: str = "Farmer") -> str:
        """Generate AI answer for farmer's question"""
        try:
            # Get relevant context from knowledge base
            context = self.knowledge_base.get_context_for_question(question, category)
            
            # Create personalized prompt
            prompt = f"""
            {self.agriculture_context}
            
            Farmer's Name: {farmer_name}
            Question Category: {category or 'General'}
            Question: {question}
            
            Relevant Context:
            {context}
            
            Please provide a helpful, practical answer addressing the farmer's specific question.
            Keep the response conversational but informative.
            """
            
            # Get AI response
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.agriculture_context},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            # Fallback response if AI service fails
            return self._get_fallback_response(question, category)
    
    def classify_question(self, question: str) -> str:
        """Classify question into appropriate category"""
        categories = {
            "weather": ["weather", "rain", "climate", "temperature", "season"],
            "crop": ["crop", "plant", "seed", "harvest", "sow", "variety"],
            "soil": ["soil", "fertilizer", "nutrient", "organic", "compost"],
            "pest": ["pest", "disease", "insect", "fungal", "yellow", "damage"],
            "irrigation": ["water", "irrigation", "drip", "sprinkler", "pump"],
            "market": ["price", "market", "sell", "rate", "mandi", "buyer"],
            "machinery": ["tractor", "equipment", "machinery", "tool", "rent"],
            "schemes": ["scheme", "subsidy", "government", "insurance", "benefit"]
        }
        
        question_lower = question.lower()
        
        for category, keywords in categories.items():
            if any(keyword in question_lower for keyword in keywords):
                return category
        
        return "general"
    
    def _get_fallback_response(self, question: str, category: Optional[str]) -> str:
        """Provide fallback response when AI service is unavailable"""
        fallback_responses = {
            "weather": "For weather information, please check your local weather forecast or consult with your local agriculture department for seasonal advice.",
            "crop": "For crop-related queries, consider consulting with local agricultural extension officers or experienced farmers in your area.",
            "soil": "For soil and fertilizer advice, it's recommended to conduct a soil test and consult with agricultural experts.",
            "pest": "For pest and disease issues, please take samples to your local agriculture office for proper identification and treatment recommendations.",
            "irrigation": "For irrigation guidance, consult with irrigation specialists or experienced farmers using similar systems in your region.",
            "market": "For current market prices, check local mandi rates or contact agricultural marketing boards.",
            "machinery": "For machinery advice, visit local dealers or agricultural equipment centers for recommendations.",
            "schemes": "For government schemes, visit your local agriculture office or check official government agriculture websites."
        }
        
        return fallback_responses.get(category, 
            "Thank you for your question. For detailed agricultural advice, please consult with local agricultural extension officers or experienced farmers in your area.")
