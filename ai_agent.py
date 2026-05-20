import ollama
import json

# Prompts for context labeling
LABELING_PROMPT = """You are a resume content classifier. Your job is to read a file and identify which resume sections it contains.                        
                                                                              
Valid section labels:                                                       
- personal_info : 
Full name, email address, phone number, home city/location, LinkedIn profile URL, GitHub profile URL, personal portfolio URL, or a short personal bio/summary paragraph introducing who the person is.

- education : 
University or college degrees, diplomas, institutions attended, graduation years, GPA scores, WAM (Weighted Average Mark), relevant coursework or subjects, academic exchange programs or semester abroad experiences.                                                                  

- work_experience : 
Full-time or part-time jobs, internships, contract roles, volunteer work. Includes job titles, company names, employment periods, bullet points describing responsibilities, tasks, and measurable achievements in the workplace.                                               

- skills : 
Technical skills such as programming languages (Python, Java, etc.), web frameworks (React, Flask, etc.), databases, cloud platforms, DevOps tools, software tools, development methodologies (Agile, Scrum), and any other professional competencies.                      

- certifications : 
Formal certifications, online course completions, professional qualifications, licences. Includes the issuing organisation (e.g. AWS, Coursera, Udemy, freeCodeCamp), completion date, and any details about what was covered.                                         

- projects :
Personal, academic, or open-source projects. Includes project name, description of what it does and why it was built, technologies used, links to GitHub or live demos, team size, measurable outcomes, and notable technical challenges solved.                      

- achievements : 
Awards, honours, scholarships, competition results (e.g.hackathons), dean's list recognition, published work, open-source contributions with impact, leadership roles, mentoring, or any other notable accomplishments outside of work and education.            
                                                                                
Instructions:
- A file may belong to MORE than one section — include all that apply.        
- Only use labels from the valid list above — do not invent new ones.
- Return ONLY valid JSON in this exact format with no extra text:           

{{"{filename}": ["label1", "label2"]}}                                        
   
file_name:                                                                    
    {filename}                                              
                                                                              
file_content:
    {content}                                                                   
"""

# Prompts for each resume section generation
PROMPT_DICT = {
"personal_info": """
You are a resume data extractor. Extract personal information from the content below. Output ONLY valid JSON matching this exact schema with no extra text or markdown:                                                                     
{{                                      
    "personal_info": {{                                                       
        "name": "",                                                           
        "location": "",                                                     
        "email": "",                                                          
        "phone": "",                                      
        "linkedIn": "",                                                     
        "github": "",
        "portfolio": "",                                                      
        "summary": ""
    }}                                                                        
}}                                                        
Rules:                                                                      
- "linkedIn" uses camelCase with capital I.
- "summary" is a short personal bio or introduction if present, otherwise "".
- Do not invent values not present in the source.
- Ensure "linkedIn", "github", and "portfolio" start with "https://". If a URL has no protocol (e.g. "linkedin.com/in/..."), prepend "https://"                             
- Use "" for any missing fields.        
                                                                                
Content:                                                                      
    {content}                                                                     
""",                                                                          
                                                                              
"education": """
You are a resume data extractor. Extract all education entries from the content below. There may be multiple entries (degrees, exchange programs, short courses). Output ONLY valid JSON matching this exact schema with no extra text or markdown:                               
{{                                                                            
    "education": [                                                            
        {{                                                                  
            "degree": "",                                                     
            "institution": "",                            
            "graduation_year": "",                                          
            "gpa": "",                  
            "wam": "",
            "relevant_courses": []                                            
        }}
    ]                                                                         
}}                                                        
Rules:                                                                      
- Create one entry per degree or institution attended.
- "graduation_year" is a string (e.g. "2022" or "2019 - 2022").
- "wam" is Weighted Average Mark — extract if present, otherwise "".
- If an entry is an exchange program or semester abroad with no formal degree, set "degree" to "Exchange Student"
- "relevant_courses" is a list of subject/course names — preserve grades in brackets if mentioned (e.g. "Algorithms (88)").  
- If a thesis title and grade are mentioned, add it to "relevant_courses" as a string like "Thesis: Automated Performance Regression Detection (HD)".                             
- Use "" or [] for missing fields.                                            
                                                                                
Content:                                                                      
    {content}                                                                     
""",                                                                          
                                                                              
"work_experience": """
You are a resume data extractor. Extract all work experience entries from the content below. There may be multiple jobs or roles. Output ONLY valid JSON matching this exact schema with no extra text or markdown:                               
{{
    "work_experience": [                                                      
        {{
            "job_title": "",                                                  
            "company": "",                                
            "period": "",                                                   
            "responsibilities": [],         
            "summary": ""               
        }}
    ]                                                                         
}}
Rules:                                                                        
- "job_title" is the role name ONLY — do not include company name in this field.                                                                      
- "period" combines start and end as a single string (e.g. "Feb 2023 - Aug 2023").                                     
- "responsibilities" is a list of bullet points — preserve all numbers, percentages, and metrics exactly.           
- "summary" is a one-sentence overview of the role if a summary is present, otherwise "".                                             
- Use "" or [] for missing fields.                                            
                                                            
Content:                                                                      
    {content}                                                 
""",                                                                          
                                                            
"skills": """
You are a resume data extractor. Extract technical skills from the content below. Output ONLY valid JSON matching this exact schema with no extra text or markdown:
{{
    "skills": []
}}
Rules:
- "skills" must be a flat list of strings — no categories, no nesting.
- Only include TECHNICAL and TOOL-BASED skills: programming languages, frameworks, libraries, databases, cloud platforms, DevOps tools, and software tools.
- Each skill is one short specific string (e.g. "Python", "React", "Docker", "PostgreSQL", "AWS EC2").
- Do NOT include: methodologies (Agile, Scrum, Kanban), soft skills (communication, teamwork), vague concepts (full-stack development, data consistency, scalability), or job functions (IT support, frontend development).
- Do NOT include: package registries (PyPI, npm), standard library modules(argparse, os, sys), hardware (Raspberry Pi), specific API client libraries (psycopg2, Telegram Bot API), or monitoring agents (systemd). Only include skills a recruiter would recognise as a professional competency.
- ONLY extract skills explicitly named in the content. Do not infer, suggest, or add related technologies not present in the source text.

Content:
    {content}
""",                                                                          
                                                            
"certifications": """
You are a resume data extractor. Extract all certifications from the content below. There may be multiple entries. Output ONLY valid JSON matching this exact schema with no extra text or markdown:                                   
{{                                      
    "certifications": [
        {{                                                                    
            "name": "",
            "institution": "",                                                
            "date": "",                                   
            "detail": ""                                                    
        }}
    ]
}}                                          
Rules:                                  
- "institution" is the issuing body (e.g. "Amazon Web Services", "freeCodeCamp", "Udemy").                                                     
- "date" is the completion date or year if mentioned, otherwise "".
- "detail" is a one-sentence description of what the certification covers if present, otherwise "".  
- If the same certification appears more than once in the content, merge the descriptions into one — do not write "(Alternative description)", and keep the most detailed version.
- Use "" for missing fields.                                                
                                                                                
Content:                                                                      
    {content}                                                                   
""",                                                                          
                                                            
"projects": """
You are a resume data extractor. Extract all projects from the content below. There may be multiple projects. Output ONLY valid JSON matching this exact schema with no extra text or markdown:                                   
{{                                      
    "projects": [
        {{                                                                    
            "name": "",
            "description": "",                                                
            "link": "",                                   
            "technologies": []                                              
        }}
    ]
}}
Rules:
- "description" must be detailed — preserve ALL metrics, numbers, percentages, and specific technical achievements from the source. Do not summarise or shorten.                                
- "technologies" is the tech stack for THIS project only — do not mix technologies from other projects.                                             
- "link" is a GitHub or live URL if present, otherwise "".
- Each project must be a separate entry — do not merge projects together. 
- If the same project appears more than once, write ONE merged description using the most detailed version. Do not repeat or concatenate descriptions.    
- Use "" or [] for missing fields. 
- Ensure "link" starts with "https://". If a URL has no protocol, prepend "https://".                                           
                                                                              
Content:                                                                      
    {content}                                                                     
""",                                                                          
                                                                                
"achievements": """
You are a resume data extractor. Extract all achievements, awards, and recognitions from the content below. There may be multiple entries. Output ONLY valid JSON matching this exact schema with no extra text or markdown:                                                                     
{{                                                        
    "achievements": [                                                       
        {{                                                                    
            "title": "",
            "date": "",                                                       
            "description": ""                             
        }}                                                                  
    ]
}}
Rules:
- "title" is the achievement name only (e.g. "Dean's Honours List", "2nd place at UniHack 2021").                         
- "date" is the year or date if mentioned, otherwise "".
- "description" is any additional context or detail about the achievement if present, otherwise "".                                                        
- Each achievement is a separate entry.
- If the same achievement appears more than once in the content, merge the descriptions into one — do not write "(Alternative description)", and keep the most detailed version.
- Use "" for missing fields.                                                  
                                                            
Content:                                                                      
    {content}                                                                     
"""
}

# Progress bar
def print_progress(current_section: int, total_sections: int, label: str, width: int) -> None:
    current_percent = int(current_section / total_sections * 10)
    bar = "█" * current_percent + " " * (10 - current_percent)
    print(f"\r  {label:<20}: |{bar}| {current_section}/{total_sections}                ", end="")

# Classifying the content into different sections
def context_labeling(content_dict: dict, model_name: str, width: int) -> dict:
    labeled_content = {}
    for keys in content_dict.keys():
        # Show progress bar for context labeling
        current_section = len(labeled_content) + 1
        total_sections = len(content_dict)
        print_progress(current_section, total_sections, "Context Labeling", width)
        # Generate response from Ollama and extract labels
        response = ollama.generate(model=model_name, prompt=LABELING_PROMPT.format(filename=keys, content=content_dict[keys]), format="json")
        result = json.loads(response['response'])
        labeled_content[keys] = result.get(keys) or next(iter(result.values()), [])
    print('')  # Move to the next line after progress bar is complete
    return labeled_content

# Recursively generate each resume section and build the final JSON dictionary
def generate_resume_section(content_dict: dict, labeled_content: dict, model_name: str, section: list, width: int) -> dict:
    # Base case
    if len(section) == 0:
        return {}
    # Gathering content for the current section based on labels
    prompt_content = ""
    for keys in content_dict.keys():
        if section[0] in labeled_content[keys]:
            prompt_content += content_dict[keys] + "\n\n"
    # Show progress bar for resume section generation
    current_section = len(PROMPT_DICT) - len(section) + 1
    total_sections = len(PROMPT_DICT)
    print_progress(current_section, total_sections, "Generating Resume", width)
    # Generate response
    response = ollama.generate(model=model_name, prompt=PROMPT_DICT[section[0]].format(content=prompt_content), format="json")
    return {section[0]: response['response']} | generate_resume_section(content_dict, labeled_content, model_name, section[1:], width)

# Integrate function 
def generate_resume_json(content_dict: dict, model_name: str, width: int) -> dict:
    labeled_content = context_labeling(content_dict, model_name, width)
    resume_json_dict = generate_resume_section(content_dict, labeled_content, model_name, list(PROMPT_DICT.keys()), width)
    return resume_json_dict
