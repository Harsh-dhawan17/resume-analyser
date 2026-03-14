import os
from dotenv import load_dotenv
import google.generativeai as genai
import re
import json

# Load environment variables from .env
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel(model_name="gemini-1.5-pro")

def calculate_ats_score(resume_text):
    """Calculate ATS score based on resume structure and content"""
    score = 0
    feedback_items = []
    
    # Check for key sections (max 20 points)
    sections = {
        'contact': r'(email|phone|linkedin|github)',
        'summary': r'(professional summary|summary|objective)',
        'experience': r'(experience|work history|employment)',
        'education': r'(education|degree|university|bachelor|master)',
        'skills': r'(skills|technical|competencies)',
        'projects': r'(projects|portfolio)'
    }
    
    found_sections = 0
    for section, pattern in sections.items():
        if re.search(pattern, resume_text.lower()):
            found_sections += 1
    
    section_score = (found_sections / len(sections)) * 20
    score += section_score
    
    # Check for formatting (max 15 points)
    lines = resume_text.split('\n')
    if len(lines) > 3:  # Has multiple lines
        score += 8
    if len(resume_text.split()) > 100:  # Sufficient content
        score += 7
    
    # Check for technical keywords (max 25 points)
    tech_keywords = {
        'python': 2, 'java': 2, 'javascript': 2, 'csharp': 2, 'c++': 2,
        'react': 2, 'angular': 2, 'vue': 2, 'nodejs': 2, 'django': 2,
        'sql': 2, 'mongodb': 2, 'aws': 2, 'azure': 2, 'docker': 2,
        'git': 1.5, 'agile': 1.5, 'api': 1.5, 'restful': 1.5,
        'machine learning': 2, 'ai': 1, 'cloud': 1.5, 'devops': 2
    }
    
    resume_lower = resume_text.lower()
    keywords_found = 0
    for keyword in tech_keywords:
        if keyword in resume_lower:
            keywords_found += tech_keywords[keyword]
    
    tech_score = min(keywords_found, 25)
    score += tech_score
    
    # Check for quantifiable achievements (max 20 points)
    if re.search(r'\d+%|\d+x|\$\d+', resume_text):
        score += 20
    
    # Check for action verbs (max 20 points)
    action_verbs = ['developed', 'designed', 'implemented', 'managed', 'led', 
                   'created', 'improved', 'optimized', 'built', 'deployed',
                   'architected', 'contributed', 'achieved', 'increased', 'reduced']
    action_count = sum(1 for verb in action_verbs if verb in resume_lower)
    action_score = min((action_count / len(action_verbs)) * 20, 20)
    score += action_score
    
    return round(min(score, 100), 1)

def extract_resume_info(resume_text):
    """Extract key information from resume"""
    info = {
        'has_contact': bool(re.search(r'(email|phone|linkedin|github|portfolio)', resume_text.lower())),
        'has_summary': bool(re.search(r'(professional summary|summary|objective)', resume_text.lower())),
        'experience_years': len(re.findall(r'\d{4}|\d{1,2}\s*(years?|yrs?)', resume_text.lower())),
        'skills_listed': len(re.findall(r'(?:skill|competenc|language|technology)[:]?', resume_text.lower())) > 0,
        'has_metrics': bool(re.search(r'\d+%|\d+x|\$\d+', resume_text)),
        'has_projects': bool(re.search(r'(project|portfolio|github|built)', resume_text.lower())),
    }
    return info

def get_improvement_suggestions(resume_text, ats_score):
    """Generate specific improvement suggestions using Gemini"""
    prompt = f"""Analyze this resume and provide ONLY a JSON response (no markdown, no code blocks) with this exact structure:
{{
    "missing_sections": ["section1", "section2"],
    "improvements": ["tip1", "tip2", "tip3", "tip4", "tip5"],
    "keywords_to_add": ["keyword1", "keyword2", "keyword3"],
    "formatting_issues": ["issue1", "issue2"]
}}

Resume:
{resume_text[:2000]}

Respond ONLY with valid JSON, no other text."""

    response = model.generate_content(prompt)
    response_text = response.text.strip()
    
    try:
        # Clean response text if it contains markdown code blocks
        if '```json' in response_text:
            response_text = response_text.split('```json')[1].split('```')[0]
        elif '```' in response_text:
            response_text = response_text.split('```')[1].split('```')[0]
        
        suggestions = json.loads(response_text)
    except:
        suggestions = {
            "missing_sections": ["Consider adding a professional summary"],
            "improvements": ["Use action verbs", "Add quantifiable achievements", "List specific technologies", "Include certifications", "Add links to projects"],
            "keywords_to_add": ["Check job descriptions for relevant keywords"],
            "formatting_issues": ["Ensure consistent formatting"]
        }
    
    return suggestions

def get_career_advice(resume_text):
    """Generate career advice using Gemini"""
    prompt = f"""Based on this resume, provide ONLY a JSON response (no markdown, no code blocks) with this exact structure:
{{
    "career_path": "Your recommended career path based on skills",
    "next_steps": ["step1", "step2", "step3"],
    "skill_gaps": ["gap1", "gap2"],
    "learning_suggestions": ["course1", "course2", "course3"],
    "job_titles": ["job1", "job2", "job3"],
    "industry_advice": "General advice for this career path"
}}

Resume:
{resume_text[:2000]}

Respond ONLY with valid JSON, no other text."""

    response = model.generate_content(prompt)
    response_text = response.text.strip()
    
    try:
        # Clean response text if it contains markdown code blocks
        if '```json' in response_text:
            response_text = response_text.split('```json')[1].split('```')[0]
        elif '```' in response_text:
            response_text = response_text.split('```')[1].split('```')[0]
        
        advice = json.loads(response_text)
    except:
        advice = {
            "career_path": "Continue building expertise in your field",
            "next_steps": ["Update skills on job boards", "Join professional communities", "Build portfolio projects"],
            "skill_gaps": ["Consider learning emerging technologies"],
            "learning_suggestions": ["Take online courses", "Practice coding", "Build projects"],
            "job_titles": ["Explore related roles"],
            "industry_advice": "Stay current with industry trends"
        }
    
    return advice

def analyze_resume(resume_text):
    """Complete resume analysis with ATS score, suggestions, and career advice"""
    try:
        ats_score = calculate_ats_score(resume_text)
        resume_info = extract_resume_info(resume_text)
        improvements = get_improvement_suggestions(resume_text, ats_score)
        career_advice = get_career_advice(resume_text)
        
        analysis = {
            "ats_score": ats_score,
            "resume_info": resume_info,
            "improvements": improvements,
            "career_advice": career_advice,
            "status": "success"
        }
        return analysis
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "ats_score": 0
        }
