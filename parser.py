import json
from model import Personal_info, Education, WorkExperience, Certification, Project, Achievement ,Resume

# Parse the ollama response(json object) to the dictionary(Python object)
def extract_json_object(ollama_response_dict: dict) -> dict:
    parsed_dict = {}
    for keys in ollama_response_dict.keys():
        parsed_response = json.loads(ollama_response_dict[keys])
        parsed_dict[keys] = parsed_response.get(keys, {})
    return parsed_dict

# Build the Resume object from the extracted JSON data
def build_resume(extracted_json: dict) -> Resume:

    # personal_info
    personal_info_data = extracted_json.get("personal_info", {})
    personal_info = Personal_info(
        name=personal_info_data.get("name") or "",
        location=personal_info_data.get("location") or "",
        email=personal_info_data.get("email") or "",
        phone=personal_info_data.get("phone") or "",
        linkedIn=personal_info_data.get("linkedIn") or "",
        github=personal_info_data.get("github") or "",
        portfolio=personal_info_data.get("portfolio") or "",
        summary=personal_info_data.get("summary") or ""
    )

    # education
    education_data = extracted_json.get("education", [])
    education_list = []
    for edu in education_data:
        education = Education(
            degree=edu.get("degree") or "",
            institution=edu.get("institution") or "",
            graduation_year=edu.get("graduation_year") or "",
            gpa=edu.get("gpa") or "",
            wam=edu.get("wam") or "",
            relevant_courses=edu.get("relevant_courses", []) 
        )
        education_list.append(education)

    # work_experience
    work_experience_data = extracted_json.get("work_experience", [])
    work_experience_list = []
    for work in work_experience_data:
        work_experience = WorkExperience(
            job_title=work.get("job_title") or "",
            company=work.get("company") or "",
            period=work.get("period") or "",
            responsibilities=work.get("responsibilities", []),
            summary=work.get("summary") or ""
        )
        work_experience_list.append(work_experience)

    # skills
    skills_data = extracted_json.get("skills", [])
    if isinstance(skills_data, dict):
        skill_list = []
        for category in skills_data.keys():
            skill_list.extend(skills_data[category])
        skill_list = list(set(skill_list))  # Remove duplicates
    else:
        skill_list = list(set(skills_data))

    # Certifications
    certifications_data = extracted_json.get("certifications", [])
    certifications_list = []
    for cert in certifications_data:
        certification = Certification(
            name=cert.get("name") or "",
            institution=cert.get("institution") or "",
            date=cert.get("date") or "",
            detail=cert.get("detail") or ""
        )
        certifications_list.append(certification)
    
    # Projects
    projects_data = extracted_json.get("projects", [])
    projects_list = []
    for proj in projects_data:
        project = Project(
            name=proj.get("name") or "",
            description=proj.get("description") or "",
            link=proj.get("link") or "",
            technologies=proj.get("technologies", [])
        )
        projects_list.append(project)
    
    # Achievements
    achievements_data = extracted_json.get("achievements", [])
    achievements_list = []
    for ach in achievements_data:
        achievement = Achievement(
            title=ach.get("title") or "",
            date=ach.get("date") or "",
            description=ach.get("description") or ""
        )
        achievements_list.append(achievement)
    
    # Build the final Resume object
    resume = Resume(
        personal_info=personal_info,
        education=education_list,
        work_experience=work_experience_list,
        skills=skill_list,
        certifications=certifications_list,
        projects=projects_list,
        achievements=achievements_list
    )
    return resume

# Integrate function
def parse_response(ollama_response_dict: dict) -> Resume:
    extracted_json = extract_json_object(ollama_response_dict)
    resume = build_resume(extracted_json)
    return resume