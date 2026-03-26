import re
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import pandas as pd
from PyPDF2 import PdfReader
from docx import Document
import spacy
from textblob import TextBlob
import json

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

class ResumeAnalyzer:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
        # Common technical skills
        self.technical_skills = [
            'python', 'java', 'javascript', 'react', 'node.js', 'sql', 'html', 'css',
            'aws', 'docker', 'kubernetes', 'git', 'machine learning', 'data science',
            'tensorflow', 'pytorch', 'mongodb', 'postgresql', 'mysql', 'redis',
            'angular', 'vue.js', 'typescript', 'c++', 'c#', '.net', 'spring boot',
            'microservices', 'api', 'rest', 'graphql', 'devops', 'ci/cd', 'jenkins',
            'linux', 'ubuntu', 'windows', 'macos', 'azure', 'gcp', 'firebase'
        ]
        
        # Common soft skills
        self.soft_skills = [
            'leadership', 'communication', 'teamwork', 'problem solving', 'analytical',
            'critical thinking', 'creativity', 'adaptability', 'time management',
            'project management', 'collaboration', 'interpersonal', 'presentation',
            'negotiation', 'strategic planning', 'decision making', 'multitasking'
        ]
        
        # Common action verbs
        self.action_verbs = [
            'developed', 'implemented', 'designed', 'created', 'managed', 'led',
            'coordinated', 'analyzed', 'optimized', 'improved', 'launched', 'built',
            'engineered', 'architected', 'deployed', 'maintained', 'tested', 'debugged'
        ]
        
        # Load spaCy model
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("Warning: spaCy model not found. Some features may be limited.")
            self.nlp = None

    def extract_text_from_pdf(self, pdf_path):
        """Extract text from PDF file"""
        text = ""
        with open(pdf_path, 'rb') as file:
            reader = PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text

    def extract_text_from_docx(self, docx_path):
        """Extract text from DOCX file"""
        doc = Document(docx_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text

    def extract_text(self, file_path):
        """Extract text from resume file"""
        if file_path.endswith('.pdf'):
            return self.extract_text_from_pdf(file_path)
        elif file_path.endswith('.docx'):
            return self.extract_text_from_docx(file_path)
        else:
            raise ValueError("Unsupported file format")

    def preprocess_text(self, text):
        """Preprocess text for analysis"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and extra whitespace
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and lemmatize
        tokens = [self.lemmatizer.lemmatize(token) for token in tokens 
                 if token not in self.stop_words and len(token) > 2]
        
        return ' '.join(tokens)

    def extract_contact_info(self, text):
        """Extract contact information"""
        contact_info = {}
        
        # Email pattern
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            contact_info['email'] = emails[0]
        
        # Phone pattern (various formats)
        phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        phones = re.findall(phone_pattern, text)
        if phones:
            contact_info['phone'] = phones[0]
        
        # LinkedIn pattern
        linkedin_pattern = r'linkedin\.com/in/[\w-]+'
        linkedin = re.findall(linkedin_pattern, text)
        if linkedin:
            contact_info['linkedin'] = 'https://' + linkedin[0]
        
        # GitHub pattern
        github_pattern = r'github\.com/[\w-]+'
        github = re.findall(github_pattern, text)
        if github:
            contact_info['github'] = 'https://' + github[0]
        
        return contact_info

    def extract_skills(self, text):
        """Extract technical and soft skills"""
        processed_text = text.lower()
        found_technical = []
        found_soft = []
        
        # Find technical skills
        for skill in self.technical_skills:
            if skill in processed_text:
                found_technical.append(skill)
        
        # Find soft skills
        for skill in self.soft_skills:
            if skill in processed_text:
                found_soft.append(skill)
        
        return {
            'technical_skills': found_technical,
            'soft_skills': found_soft
        }

    def extract_experience(self, text):
        """Extract work experience information"""
        experience = []
        
        # Look for experience patterns
        experience_patterns = [
            r'(\d+)\s*(?:years?|yrs?)\s*(?:of\s*)?(?:experience|exp)',
            r'(\d+)\s*[-+]\s*(\d+)\s*(?:years?|yrs?)\s*(?:of\s*)?(?:experience|exp)',
            r'experience[:\s]*(\d+)\s*(?:years?|yrs?)',
        ]
        
        for pattern in experience_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                if len(matches[0]) == 2:
                    experience.append(f"{matches[0][0]}-{matches[0][1]} years")
                else:
                    experience.append(f"{matches[0][0]} years")
                break
        
        return experience

    def extract_education(self, text):
        """Extract education information"""
        education = []
        
        # Common degree patterns
        degree_patterns = [
            r'(?:bachelor|master|phd|doctorate|associate|b\.s\.|m\.s\.|ph\.d\.).*?(?:degree|in)',
            r'(?:computer science|engineering|business|arts|science).*?(?:degree|bachelor|master|phd)',
            r'university|college|institute',
        ]
        
        sentences = sent_tokenize(text)
        for sentence in sentences:
            for pattern in degree_patterns:
                if re.search(pattern, sentence, re.IGNORECASE):
                    education.append(sentence.strip())
                    break
        
        return education

    def calculate_readability_score(self, text):
        """Calculate readability score using TextBlob"""
        blob = TextBlob(text)
        return {
            'polarity': blob.sentiment.polarity,  # -1 to 1 (negative to positive)
            'subjectivity': blob.sentiment.subjectivity,  # 0 to 1 (objective to subjective)
            'readability': len(text.split()) / len(sent_tokenize(text))  # Average words per sentence
        }

    def calculate_completeness_score(self, analysis_result):
        """Calculate resume completeness score"""
        score = 0
        max_score = 100
        
        # Contact info (20 points)
        if analysis_result.get('contact_info'):
            contact_fields = len(analysis_result['contact_info'])
            score += min(contact_fields * 5, 20)
        
        # Skills (30 points)
        skills = analysis_result.get('skills', {})
        tech_skills = len(skills.get('technical_skills', []))
        soft_skills = len(skills.get('soft_skills', []))
        score += min(tech_skills * 2, 20) + min(soft_skills * 2, 10)
        
        # Experience (25 points)
        if analysis_result.get('experience'):
            score += 25
        
        # Education (15 points)
        if analysis_result.get('education'):
            score += 15
        
        # Overall quality (10 points)
        if analysis_result.get('readability'):
            readability = analysis_result['readability']
            if readability.get('readability', 0) > 10 and readability.get('readability', 0) < 25:
                score += 10
        
        return min(score, max_score)

    def generate_recommendations(self, analysis_result):
        """Generate improvement recommendations"""
        recommendations = []
        
        # Contact info recommendations
        contact_info = analysis_result.get('contact_info', {})
        if not contact_info.get('email'):
            recommendations.append("Add your email address")
        if not contact_info.get('phone'):
            recommendations.append("Add your phone number")
        if not contact_info.get('linkedin'):
            recommendations.append("Add your LinkedIn profile URL")
        
        # Skills recommendations
        skills = analysis_result.get('skills', {})
        if len(skills.get('technical_skills', [])) < 5:
            recommendations.append("Add more technical skills to showcase your expertise")
        if len(skills.get('soft_skills', [])) < 3:
            recommendations.append("Include soft skills to demonstrate interpersonal abilities")
        
        # Experience recommendations
        if not analysis_result.get('experience'):
            recommendations.append("Clearly state your years of experience")
        
        # Education recommendations
        if not analysis_result.get('education'):
            recommendations.append("Add your educational background")
        
        # Readability recommendations
        readability = analysis_result.get('readability', {})
        if readability.get('readability', 0) > 25:
            recommendations.append("Consider using shorter sentences for better readability")
        elif readability.get('readability', 0) < 10:
            recommendations.append("Consider using more detailed sentences")
        
        return recommendations

    def analyze_text(self, text):
        """Analyze resume text"""
        # Preprocess text
        processed_text = self.preprocess_text(text)
        
        # Extract information
        contact_info = self.extract_contact_info(text)
        skills = self.extract_skills(text)
        experience = self.extract_experience(text)
        education = self.extract_education(text)
        readability = self.calculate_readability_score(text)
        
        # Calculate scores
        completeness_score = self.calculate_completeness_score({
            'contact_info': contact_info,
            'skills': skills,
            'experience': experience,
            'education': education,
            'readability': readability
        })
        
        # Generate recommendations
        recommendations = self.generate_recommendations({
            'contact_info': contact_info,
            'skills': skills,
            'experience': experience,
            'education': education,
            'readability': readability
        })
        
        return {
            'contact_info': contact_info,
            'skills': skills,
            'experience': experience,
            'education': education,
            'readability': readability,
            'completeness_score': completeness_score,
            'recommendations': recommendations,
            'word_count': len(text.split()),
            'text_length': len(text)
        }

    def analyze_resume(self, file_path):
        """Analyze resume from file"""
        text = self.extract_text(file_path)
        return self.analyze_text(text)
