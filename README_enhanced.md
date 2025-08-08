# 🌾 Enhanced Agriculture Advisory App

An AI-powered Q&A system for farmers with advanced features including authentication, database storage, and comprehensive agricultural guidance.

## ✨ Features

### 🤖 AI-Powered Responses
- **OpenAI Integration**: Enhanced responses using GPT-3.5-turbo (optional)
- **Intelligent Fallback**: Advanced rule-based system when OpenAI is unavailable
- **Context-Aware**: Personalized responses based on farmer location and farm details
- **Category Detection**: Automatic categorization of questions

### 📊 Database & Analytics
- **SQLAlchemy ORM**: Robust database management
- **Question History**: Track all farmer interactions
- **Farmer Profiles**: Store farmer information for personalized advice
- **Feedback System**: Collect user feedback to improve responses
- **Analytics Dashboard**: View usage statistics and trends

### 🔐 Security & Authentication
- **JWT Authentication**: Secure user sessions
- **Password Hashing**: Bcrypt encryption for user passwords
- **API Security**: Protected endpoints with authentication
- **Environment Variables**: Secure configuration management

### 🎨 Enhanced User Interface
- **Modern Design**: Clean, responsive interface
- **Category Cards**: Visual browsing of agricultural topics
- **Mobile Optimized**: Works seamlessly on all devices
- **Interactive Elements**: Dynamic form handling and feedback
- **Progressive Enhancement**: Works without JavaScript

### 📱 Agricultural Categories
1. **🌦️ Weather & Climate** - Forecasts, seasonal planning, climate advice
2. **🌱 Crop Planning** - Crop selection, rotation, profitability analysis
3. **🧪 Soil & Fertilizer** - Soil health, fertilizer recommendations, organic methods
4. **🐛 Pest & Disease Control** - Pest identification, treatment solutions, prevention
5. **💧 Water & Irrigation** - Water management, irrigation systems, conservation
6. **🏷️ Market Prices & Selling** - Current rates, selling platforms, market trends
7. **🚜 Machinery & Tools** - Equipment recommendations, rental options, maintenance
8. **🏛️ Schemes & Subsidies** - Government benefits, eligibility, application process

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- pip package manager
- Optional: Docker for containerization
- Optional: OpenAI API key for enhanced responses

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd agriculture-advisory-app
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Run the enhanced application**
   ```bash
   python main_enhanced.py
   ```

6. **Access the application**
   - Open your browser to: http://localhost:8000
   - API documentation: http://localhost:8000/docs
   - Health check: http://localhost:8000/health

### Using Docker

1. **Build and run with docker-compose**
   ```bash
   docker-compose up --build
   ```

2. **Access the containerized application**
   - Application: http://localhost:8000
   - PostgreSQL (if enabled): localhost:5432

## 📁 Project Structure

```
agriculture-advisory-app/
├── main_enhanced.py          # Enhanced FastAPI application
├── main_simple.py           # Simple version (original)
├── database.py              # Database models and configuration
├── auth.py                  # Authentication utilities
├── enhanced_ai_service.py   # AI service with OpenAI integration
├── requirements.txt         # Python dependencies
├── Dockerfile              # Docker configuration
├── docker-compose.yml      # Docker Compose setup
├── .env                    # Environment configuration
├── README_enhanced.md      # This file
├── data/                   # Database files (SQLite)
│   └── knowledge.json      # Agricultural knowledge base
├── models/                 # Data models
│   ├── __init__.py
│   └── categories.py
├── services/               # Business logic services
│   ├── __init__.py
│   ├── ai_service.py
│   └── knowledge_base.py
├── static/                 # Static assets
│   ├── script.js
│   └── style.css
└── templates/              # HTML templates
    ├── answer.html
    ├── dashboard.html
    └── error.html
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following configuration:

```env
# OpenAI Configuration (optional)
OPENAI_API_KEY=your_openai_api_key_here

# Database Configuration
DATABASE_URL=sqlite:///./agriculture_app.db
# For PostgreSQL: postgresql://user:password@localhost/database

# Security Configuration
SECRET_KEY=your_secret_key_here
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application Configuration
APP_HOST=0.0.0.0
APP_PORT=8000
DEBUG=True
```

## 🌐 API Endpoints

### Public Endpoints
- `GET /` - Main dashboard
- `POST /ask` - Submit agricultural questions
- `GET /health` - Health check
- `GET /categories` - Browse categories
- `GET /history` - View question history

### API Endpoints
- `GET /api/categories` - Get categories (JSON)
- `GET /api/stats` - Application statistics
- `POST /feedback` - Submit feedback

## 🤖 AI Integration

### OpenAI Setup (Optional)
1. Get an API key from OpenAI
2. Add it to your `.env` file:
   ```env
   OPENAI_API_KEY=sk-your-api-key-here
   ```
3. The app automatically uses OpenAI when available, falls back to rule-based responses otherwise

### Customizing AI Responses
Edit `enhanced_ai_service.py` to:
- Modify system prompts
- Add new categories
- Enhance rule-based responses
- Integrate other AI services

## 🐳 Docker Deployment

### Build Docker Image
```bash
docker build -t agriculture-advisory-app .
```

### Run Container
```bash
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=your_key_here \
  -v $(pwd)/data:/app/data \
  agriculture-advisory-app
```

### Docker Compose (Recommended)
```bash
# Development
docker-compose up

# Production
docker-compose -f docker-compose.prod.yml up -d
```

## ☁️ Cloud Deployment

### Azure Container Apps
1. Push to Azure Container Registry
2. Deploy to Azure Container Apps
3. Configure environment variables
4. Set up Azure SQL Database (optional)

### AWS/GCP
- Deploy to ECS/Cloud Run
- Use RDS/Cloud SQL for database
- Configure environment variables

## 📊 Monitoring & Analytics

### Health Monitoring
- Health check endpoint: `/health`
- Application metrics available
- Database connection monitoring

### User Analytics
- Question categorization tracking
- Response quality metrics (feedback)
- User engagement patterns
- Popular question types

## 🛠️ Development

### Code Structure
- **main_enhanced.py**: Main application with all features
- **main_simple.py**: Simplified version for reference
- **database.py**: SQLAlchemy models and database setup
- **auth.py**: Authentication and security utilities
- **enhanced_ai_service.py**: AI service with OpenAI integration

### Adding New Features
1. **New Categories**: Update `categories_data` in main file
2. **New AI Rules**: Extend `enhanced_ai_service.py`
3. **New Endpoints**: Add to main application file
4. **Database Changes**: Create migrations in `database.py`

### Testing
```bash
# Run basic tests
python -m pytest

# Test API endpoints
curl http://localhost:8000/health

# Test AI responses
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "question=How to grow wheat&farmer_name=TestUser"
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License. See LICENSE file for details.

## 🆘 Support

### Agricultural Emergency Contacts
- **Kisan Call Center**: 1800-180-1551 (24/7 free helpline)
- **Veterinary Helpline**: 1800-011-1313
- **Weather Helpline**: 1800-180-1212

### Technical Support
- Create an issue in the repository
- Email: support@agriculture-advisory.com
- Documentation: [Link to docs]

## 🙏 Acknowledgments

- Indian farmers for inspiring this project
- OpenAI for AI capabilities
- FastAPI community for excellent framework
- Agricultural extension services for domain knowledge

---

**Built with ❤️ for farmers worldwide | Empowering Agriculture with AI Technology**
