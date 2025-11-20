# AI Notes Summarizer – Using NLP & CNN

A complete, professional website and API for AI-powered text summarization using Natural Language Processing and Convolutional Neural Networks.

## 🚀 Features

- **Abstractive + Extractive Summarization**: Combines the best of both approaches
- **CNN-enhanced Text Processing**: Hierarchical feature extraction for better context understanding
- **Formula & Definition Preservation**: Maintains technical accuracy
- **Multi-length Summary Options**: Short, medium, or long summaries
- **Reduced Hallucination**: Rule-based fact-checking and validation
- **High Accuracy Metrics**: ROUGE and BERTScore evaluation
- **Multi-format Support**: PDF, DOCX, TXT file uploads
- **Multi-language Support**: 10+ languages supported
- **Modern UI/UX**: Glassmorphism design with dark/light mode
- **Fast API-based Processing**: Scalable backend architecture

## 📁 Project Structure

```
kg book/
├── index.html              # Landing page
├── features.html           # Features page
├── architecture.html       # Technical architecture
├── summarizer.html         # Main summarizer tool
├── research.html           # Research documentation
├── about.html              # About page with contact form
├── css/
│   └── style.css          # Main stylesheet (glassmorphism, dark mode)
├── js/
│   ├── main.js            # Theme, navbar, animations, chatbot
│   └── summarizer.js      # Summarizer functionality
├── api/
│   ├── main.py            # FastAPI backend
│   ├── summarizer.py      # Summarization service
│   └── requirements.txt   # Python dependencies
├── Dockerfile             # Docker configuration
└── README.md              # This file
```

## 🛠️ Setup Instructions

### Frontend Setup

1. **Clone or download the project**
   ```bash
   cd "kg book"
   ```

2. **Open in browser**
   - Simply open `index.html` in a modern web browser
   - Or use a local server:
     ```bash
     # Python 3
     python -m http.server 8080
     
     # Node.js
     npx http-server -p 8080
     ```

3. **Access the website**
   - Open `http://localhost:8080` in your browser

### Backend Setup (Optional)

The frontend works in demo mode without the backend. For full functionality:

1. **Install Python dependencies**
   ```bash
   cd api
   pip install -r requirements.txt
   ```

2. **Run the FastAPI server**
   ```bash
   python main.py
   ```
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

3. **Update API URL in frontend**
   - Edit `js/summarizer.js`
   - Update `API_BASE_URL` if your backend runs on a different port

4. **Test the API**
   - Visit `http://localhost:8000/docs` for interactive API documentation
   - Visit `http://localhost:8000/api/health` for health check

## 🐳 Docker Deployment

### Build and Run with Docker

```bash
# Build the image
docker build -t ai-summarizer .

# Run the container
docker run -p 8000:8000 ai-summarizer
```

## 📱 Usage

### Using the Summarizer

1. **Navigate to "Try It" page**
2. **Choose input method:**
   - Paste text directly
   - Upload PDF, DOCX, or TXT file
3. **Configure options:**
   - Select summary length (short/medium/long)
   - Choose language
   - Enable/disable CNN mode
4. **Click "Generate Summary"**
5. **View results:**
   - Generated summary with highlighted key terms
   - Evaluation metrics (ROUGE, BERTScore)
   - Download as PDF or TXT

### Features Overview

- **Homepage**: Animated hero section with project overview
- **Features**: Detailed feature list with comparison table
- **Architecture**: Technical workflow and system design
- **Research**: Complete documentation with datasets, metrics, and future scope
- **About**: Developer information and contact form

## 🎨 UI/UX Features

- **Glassmorphism Design**: Modern frosted glass effect with backdrop blur
- **Neon Blue Accents**: Professional tech-style color scheme
- **Dark/Light Mode**: Toggle between themes (saved in localStorage)
- **Smooth Animations**: Scroll-triggered animations and transitions
- **Responsive Design**: Mobile-friendly layout
- **Scroll Progress Indicator**: Visual progress bar at top
- **AI Chatbot**: Interactive assistant for user queries
- **Loading States**: Animated spinners during processing

## 🔧 Technology Stack

### Frontend
- HTML5, CSS3, JavaScript (ES6+)
- Pure CSS (no frameworks) with CSS Variables
- Intersection Observer API for animations
- Fetch API for backend communication

### Backend
- Python 3.8+
- FastAPI (async web framework)
- PyPDF2, python-docx (file processing)
- NumPy (numerical operations)

### Production-Ready Additions (Optional)
- Transformers library (Hugging Face)
- PyTorch/TensorFlow for model inference
- ROUGE-score and BERTScore libraries
- Redis for caching
- PostgreSQL for data storage

## 📊 API Endpoints

### `GET /`
Health check and API information

### `GET /api/health`
Detailed health status

### `POST /api/summarize`
Main summarization endpoint
- **Form Data:**
  - `text` (optional): Text to summarize
  - `file` (optional): PDF/DOCX/TXT file
  - `length`: "short" | "medium" | "long"
  - `language`: Language code (e.g., "en")
  - `cnn_mode`: true | false

### `POST /api/summarize-text`
JSON-based summarization
- **Body:** `SummarizeRequest` model

## 🚀 Deployment

### GitHub Pages (Recommended)

1. Push code to GitHub repository
2. Go to Settings → Pages
3. Select branch and folder
4. Your site will be live at `https://username.github.io/repository`

### Other Hosting Options

- **Netlify**: Drag and drop the folder
- **Vercel**: Connect GitHub repository
- **AWS S3 + CloudFront**: Static site hosting
- **Heroku**: For backend API deployment

## 📝 Development Notes

### Adding Real AI Models

To integrate actual transformer models:

1. Install dependencies:
   ```bash
   pip install transformers torch sentencepiece
   ```

2. Update `api/summarizer.py`:
   - Load pre-trained models (T5, BART, PEGASUS)
   - Implement actual CNN feature extraction
   - Use rouge-score and bert-score libraries

3. Consider GPU support for faster inference

### Customization

- **Colors**: Edit CSS variables in `css/style.css`
- **Content**: Modify HTML files directly
- **API URL**: Update `API_BASE_URL` in `js/summarizer.js`

## 📄 License

This project is created for educational purposes by Karthik Ganesh (IARE – CSE AI & ML).

## 👤 Developer

**Karthik Ganesh**  
IARE – CSE (AI & ML)

## 🙏 Acknowledgments

- Hugging Face for transformer models
- FastAPI team for the excellent framework
- Open-source NLP community

## 🔮 Future Enhancements

- Real-time streaming summarization
- Multi-modal support (images, tables)
- Browser extension
- Mobile apps (iOS & Android)
- Advanced visualization of metrics
- Collaborative summarization features

---

**Built with ❤️ using NLP & CNN Technology**

