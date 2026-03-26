# Resume Analyzer

A professional web-based resume analysis tool that helps job seekers evaluate and improve their resumes. The application analyzes resumes for completeness, skills, experience, and provides actionable recommendations.

## Features

- **File Upload**: Support for PDF and DOCX resume files
- **Text Input**: Direct text input option for quick analysis
- **Contact Information Extraction**: Automatically extracts email, phone, LinkedIn, and GitHub profiles
- **Skills Analysis**: Identifies technical and soft skills
- **Experience Detection**: Extracts work experience information
- **Education Background**: Identifies educational qualifications
- **Completeness Scoring**: Provides a comprehensive score (0-100) for resume quality
- **Readability Analysis**: Evaluates text readability and sentiment
- **Personalized Recommendations**: Offers specific suggestions for improvement
- **Modern UI**: Clean, responsive interface with interactive charts
- **Drag & Drop**: Intuitive file upload with drag-and-drop support

## Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, Tailwind CSS, JavaScript, Chart.js
- **Text Processing**: NLTK, spaCy, TextBlob
- **Document Parsing**: PyPDF2, python-docx
- **Machine Learning**: scikit-learn for text analysis

## Installation

1. **Clone the repository** (if using version control):
   ```bash
   git clone <repository-url>
   cd resume-analyzer
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Download spaCy model**:
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Run the application**:
   ```bash
   python app.py
   ```

6. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

### Method 1: File Upload
1. Click on the upload area or drag and drop your resume file
2. Supported formats: PDF, DOCX (Maximum size: 16MB)
3. Click "Analyze Resume" to process your file

### Method 2: Text Input
1. Click "Text Input" button
2. Paste your resume text in the textarea
3. Click "Analyze Text" to process

### Understanding Results

The analysis provides:

- **Overall Score**: 0-100 scale indicating resume completeness
- **Contact Information**: Extracted email, phone, LinkedIn, GitHub
- **Skills Analysis**: 
  - Technical skills (programming languages, tools, technologies)
  - Soft skills (communication, leadership, etc.)
- **Experience**: Detected work experience duration
- **Education**: Educational background information
- **Recommendations**: Personalized suggestions for improvement

## Project Structure

```
resume-analyzer/
├── app.py                 # Flask web application
├── resume_analyzer.py     # Core analysis engine
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main web interface
├── uploads/              # Temporary file storage
└── README.md            # This file
```

## API Endpoints

### POST /upload
Upload and analyze a resume file.

**Request**: 
- Content-Type: multipart/form-data
- File: Resume file (PDF/DOCX)

**Response**: JSON object with analysis results

### POST /analyze_text
Analyze resume text directly.

**Request**: 
- Content-Type: application/json
- Body: `{ "text": "resume text here" }`

**Response**: JSON object with analysis results

## Analysis Features

### Contact Information Extraction
- Email addresses
- Phone numbers (multiple formats)
- LinkedIn profiles
- GitHub profiles

### Skills Detection
- **Technical Skills**: Programming languages, frameworks, databases, cloud platforms
- **Soft Skills**: Communication, leadership, problem-solving, etc.

### Text Analysis
- Readability scoring
- Sentiment analysis
- Word count and text statistics
- Keyword extraction

### Scoring Algorithm
The completeness score is calculated based on:
- Contact information (20 points)
- Skills diversity (30 points)
- Experience details (25 points)
- Education background (15 points)
- Readability and structure (10 points)

## Customization

### Adding New Skills
Edit the `technical_skills` and `soft_skills` lists in `resume_analyzer.py` to customize skill detection.

### Modifying Scoring
Adjust the scoring weights in the `calculate_completeness_score` method.

### Adding New File Formats
Extend the `extract_text` method to support additional document formats.

## Troubleshooting

### Common Issues

1. **spaCy Model Error**: 
   ```bash
   python -m spacy download en_core_web_sm
   ```

2. **NLTK Data Missing**: The application automatically downloads required NLTK data on first run.

3. **File Upload Issues**: Ensure file size is under 16MB and format is PDF or DOCX.

4. **Port Already in Use**: Change the port in `app.py`:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions, please create an issue in the repository or contact the development team.

---

**Note**: This tool provides suggestions based on common resume best practices. Always consider your specific industry and target job when implementing recommendations.
