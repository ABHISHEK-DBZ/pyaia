from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from typing import Optional, List
import os
import json
import uvicorn

# Simple configuration - no external dependencies for now
class SimpleConfig:
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "")
        
config = SimpleConfig()

# Initialize FastAPI app
app = FastAPI(
    title="Agriculture Advisory App",
    description="AI-powered Q&A system for farmers",
    version="1.0.0"
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

# Initialize services
ai_service = AIService()
knowledge_base = KnowledgeBase()
category_service = CategoryService()

# Pydantic models
class QuestionRequest(BaseModel):
    question: str
    category: Optional[str] = None
    farmer_name: Optional[str] = "Farmer"

class QuestionResponse(BaseModel):
    answer: str
    category: str
    confidence: float
    related_questions: List[str]

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Main dashboard page"""
    categories = category_service.get_all_categories()
    return templates.TemplateResponse(
        "dashboard.html", 
        {
            "request": request,
            "categories": categories,
            "farmer_name": "Farmer"
        }
    )

@app.get("/categories", response_model=List[dict])
async def get_categories():
    """Get all available categories"""
    return category_service.get_all_categories()

@app.get("/categories/{category_id}/questions")
async def get_category_questions(category_id: str):
    """Get example questions for a specific category"""
    questions = category_service.get_category_questions(category_id)
    if not questions:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"category": category_id, "questions": questions}

@app.post("/ask", response_model=QuestionResponse)
async def ask_question(question_data: QuestionRequest):
    """Process farmer's question and return AI-generated answer"""
    try:
        # Get AI response
        answer = await ai_service.get_answer(
            question_data.question,
            question_data.category,
            question_data.farmer_name
        )
        
        # Determine category if not provided
        if not question_data.category:
            question_data.category = ai_service.classify_question(question_data.question)
        
        # Get related questions
        related_questions = knowledge_base.get_related_questions(
            question_data.question, 
            question_data.category
        )
        
        return QuestionResponse(
            answer=answer,
            category=question_data.category,
            confidence=0.85,  # Mock confidence score
            related_questions=related_questions
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing question: {str(e)}")

@app.post("/ask-form")
async def ask_question_form(
    request: Request,
    question: str = Form(...),
    category: Optional[str] = Form(None),
    farmer_name: Optional[str] = Form("Farmer")
):
    """Handle form submission from web interface"""
    try:
        question_data = QuestionRequest(
            question=question,
            category=category,
            farmer_name=farmer_name
        )
        
        response = await ask_question(question_data)
        
        return templates.TemplateResponse(
            "answer.html",
            {
                "request": request,
                "question": question,
                "answer": response.answer,
                "category": response.category,
                "related_questions": response.related_questions,
                "farmer_name": farmer_name
            }
        )
    except Exception as e:
        return templates.TemplateResponse(
            "error.html",
            {
                "request": request,
                "error": str(e)
            }
        )

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Agriculture Advisory App"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
