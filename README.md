# AI Resume Analyzer

A modern, aesthetic web application powered by GPT-5 via PayperQ API that provides comprehensive resume analysis and optimization recommendations.

## 🚀 Features

- **AI-Powered Analysis**: Comprehensive resume analysis using GPT-5 technology
- **ATS Optimization**: Optimize resumes for Applicant Tracking Systems
- **Skills Assessment**: Detailed analysis of technical and soft skills
- **Real-time Feedback**: Instant analysis with actionable recommendations
- **Modern UI**: Clean, responsive design with Tailwind CSS
- **Session Management**: Secure user authentication and session handling

## 📂 Project Structure

```
ai-resume-analyzer/
│
├── backend/                     
│   ├── app.py                   # Main FastAPI backend
│   ├── requirements.txt         # Python dependencies
│   └── services/
│       └── payperq_analyzer.py  # PayperQ API integration
│
├── frontend/                    
│   ├── src/
│   │   ├── App.jsx              
│   │   ├── index.jsx            
│   │   ├── pages/
│   │   │   ├── Landing.jsx      # Hero + CTA
│   │   │   ├── About.jsx        # About Us
│   │   │   ├── Login.jsx        # Login form
│   │   │   └── Dashboard.jsx    # Dashboard (after login)
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── Footer.jsx
│   │   │   └── Card.jsx
│   │   └── styles/              
│   ├── package.json
│   └── tailwind.config.js
│
├── env.example                  # Environment variables template
├── README.md
└── docker-compose.yml           # Docker setup
```

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn
- PayperQ API key

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd ai-resume-analyzer/backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp ../env.example .env
   # Edit .env and add your PayperQ API key
   ```

5. Run the backend server:
   ```bash
   python app.py
   ```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd ai-resume-analyzer/frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

The frontend will be available at `http://localhost:3000`

## 🐳 Docker Setup

### Using Docker Compose

1. Copy the environment file:
   ```bash
   cp env.example .env
   # Edit .env and add your PayperQ API key
   ```

2. Build and run with Docker Compose:
   ```bash
   docker-compose up --build
   ```

This will start both the backend and frontend services.

### Manual Docker Build

#### Backend
```bash
cd backend
docker build -t ai-resume-analyzer-backend .
docker run -p 8000:8000 --env-file ../.env ai-resume-analyzer-backend
```

#### Frontend
```bash
cd frontend
docker build -t ai-resume-analyzer-frontend .
docker run -p 3000:3000 ai-resume-analyzer-frontend
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
# PayperQ API Configuration
PAYPERQ_API_KEY=your_api_key_here

# Backend Configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000

# Frontend Configuration
FRONTEND_PORT=3000
```

### PayperQ API Setup

1. Sign up for a PayperQ API account
2. Get your API key from the dashboard
3. Add the API key to your `.env` file
4. The application will automatically use the API for resume analysis

## 📱 Usage

### Demo Login

For demonstration purposes, you can use any username and password to login to the application.

### Resume Analysis

1. **Login**: Use any credentials to access the dashboard
2. **Upload**: Paste your resume text in the text area
3. **Analyze**: Click "Analyze Resume" to get AI-powered insights
4. **Review**: View comprehensive analysis including:
   - Overall score and ATS compatibility
   - Strengths and areas for improvement
   - Skills assessment
   - Personalized recommendations
   - Experience level analysis

## 🔌 API Endpoints

### Authentication
- `POST /login` - User login
- `GET /verify-session` - Verify session token
- `POST /logout` - User logout

### Resume Analysis
- `POST /analyze_resume` - Analyze resume text

### Example API Usage

```bash
# Login
curl -X POST http://localhost:8000/login \
  -H "Content-Type: application/json" \
  -d '{"username": "demo", "password": "demo"}'

# Analyze Resume
curl -X POST http://localhost:8000/analyze_resume \
  -H "Content-Type: application/json" \
  -d '{"resume_text": "Your resume content here", "session_token": "your_session_token"}'
```

## 🎨 UI Components

The application includes several reusable components:

- **Navbar**: Navigation with authentication state
- **Footer**: Site footer with links and information
- **Card**: Flexible card component with variants
- **FeatureCard**: Specialized card for features
- **StatCard**: Card for displaying statistics
- **AnalysisCard**: Card for analysis results

## 🚀 Deployment

### Production Build

#### Frontend
```bash
cd frontend
npm run build
```

#### Backend
The backend is ready for production deployment with FastAPI and Uvicorn.

### Environment Considerations

- Set `NODE_ENV=production` for the frontend
- Configure proper CORS origins for production
- Use environment variables for all sensitive data
- Set up proper logging and monitoring

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:
- Check the documentation
- Review the API endpoints
- Check the console for error messages
- Ensure your PayperQ API key is correctly configured

## 🔮 Future Enhancements

- File upload functionality for PDF/DOC resumes
- Advanced analytics dashboard
- Resume templates and suggestions
- Integration with job boards
- Batch resume analysis
- Export analysis reports
