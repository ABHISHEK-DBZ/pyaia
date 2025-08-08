# Contributing to Agriculture Advisory App 🌾

Thank you for your interest in contributing to this AI-powered agriculture advisory system! We welcome contributions from developers, farmers, agricultural experts, and anyone passionate about helping farmers with technology.

## 🎯 Ways to Contribute

### 1. **Agricultural Knowledge** 🧠
- Add region-specific farming practices
- Include local crop varieties and their requirements
- Contribute market pricing data for different regions
- Share traditional farming wisdom and modern techniques

### 2. **Code Improvements** 💻
- Enhance AI response quality
- Add new agricultural categories
- Improve user interface and experience
- Optimize performance and scalability

### 3. **Language Support** 🌍
- Translate content to regional languages
- Add multilingual support for farmer questions
- Provide local dialect support

### 4. **Testing & Bug Reports** 🐛
- Test the app with real farming scenarios
- Report bugs and issues
- Suggest improvements based on farmer feedback

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Basic understanding of FastAPI
- Interest in agriculture and farming

### Setup Development Environment

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/agriculture-advisory-app.git
   cd agriculture-advisory-app
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Development Server**
   ```bash
   uvicorn main_simple:app --reload
   ```

## 📝 Contribution Guidelines

### Code Style
- Follow PEP 8 standards
- Use descriptive variable names related to agriculture
- Add comprehensive docstrings for all functions
- Include type hints for better code clarity

### Agricultural Content Guidelines
- Provide practical, actionable advice
- Include specific measurements and costs where applicable
- Consider regional variations in farming practices
- Support both traditional and modern farming techniques
- Always prioritize farmer safety and sustainable practices

### Example Quality Standards

**Good Agricultural Answer:**
```
🌱 **Tomato Pest Control:**
• **Early Blight**: Use Mancozeb 75% WP @ 2g/liter water
• **Whitefly**: Yellow sticky traps + Imidacloprid 17.8% SL @ 0.3ml/liter
• **Fruit Borer**: Bt spray @ 2g/liter every 10 days
• **Cost**: ₹500-800 per acre for complete protection
• **Timing**: Evening application (6-8 PM) for best results
```

### Commit Messages
Use clear, descriptive commit messages:
- `feat: add drip irrigation cost calculator`
- `fix: correct fertilizer application rates for wheat`
- `docs: add regional crop calendar for Punjab`
- `style: improve mobile responsive design`

## 🔄 Pull Request Process

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**
   - Write clean, documented code
   - Test thoroughly with agricultural scenarios
   - Ensure mobile compatibility

3. **Test Your Changes**
   ```bash
   # Run the app and test manually
   uvicorn main_simple:app --reload
   
   # Test different farming questions
   # Verify answer quality and accuracy
   ```

4. **Commit and Push**
   ```bash
   git add .
   git commit -m "feat: add organic farming guidance section"
   git push origin feature/your-feature-name
   ```

5. **Submit Pull Request**
   - Provide clear description of changes
   - Include screenshots if UI changes
   - Mention any agricultural experts consulted
   - Add test cases for new features

## 🌾 Agricultural Content Review

All agricultural content goes through review process:

1. **Technical Accuracy**: Verified by agricultural experts
2. **Regional Relevance**: Applicable to target farming regions  
3. **Safety Standards**: Follows safe farming practices
4. **Cost Accuracy**: Pricing information is current and realistic
5. **Practical Implementation**: Farmers can actually follow the advice

## 📞 Getting Help

- **Technical Issues**: Create GitHub issue with `bug` label
- **Agricultural Questions**: Create issue with `agriculture` label
- **Feature Requests**: Create issue with `enhancement` label
- **General Discussion**: Use GitHub Discussions

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- App about page
- Annual contributor appreciation

## 📜 Code of Conduct

- Be respectful to all contributors
- Focus on constructive feedback
- Prioritize farmer welfare in all decisions
- Respect traditional farming knowledge while promoting modern techniques
- Ensure all advice is practical and affordable for small farmers

## 🎯 Priority Areas

Currently looking for contributions in:
- **Regional Crop Calendars**: State/region-specific planting schedules
- **Market Price APIs**: Integration with local mandi pricing
- **Weather Integration**: Real-time weather advisory
- **Multilingual Support**: Hindi, Telugu, Tamil, Punjabi translations
- **Mobile App**: React Native or Flutter version
- **Offline Capability**: Core features work without internet

---

**Thank you for helping farmers grow better crops! 🌾👨‍🌾**

Every contribution, no matter how small, makes a difference in a farmer's life.
