import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
api_key=os.getenv("GROQ_API_KEY")
if not api_key:
  raise ValueError("api key is not set")
model=os.getenv("LLM_MODEL")
if not model:
    raise ValueError("LLM_MODEL is not set")

client=Groq(api_key=api_key)

jd="""
we are hiring a backend developer
required skills:
- python
- django
- rest api
-postgresql
-docker
-2+ years of experience
"""

resume="""
Name: John Doe
experience: 3 years
skills:
- python


-fastapi

projects:
- project 1: E-commerce website
  description: Developed a full-fledged e-commerce website using Django and PostgreSQL. Implemented REST APIs for product management, user authentication, and order processing. Deployed the application using Docker containers.
- project 2: Social Media Platform
  description: Built a social media platform with features like user profiles, posts, comments, and likes. Utilized Django for backend development and PostgreSQL for database management. Implemented RESTful APIs for seamless interaction between frontend and backend.
  
"""
def ask_llm(sys_prompt,user_prompt):
    role="system"
    msg={"role":role,"content":sys_prompt}
    messages=[msg]
    role="user"
    msg={"role":role,"content":user_prompt}
    messages.append(msg)
    res=client.chat.completions.create(model=model,messages=messages)
    return res.choices[0].message.content

def step1_resume_extract():
    system_prompt="""
    You are a resume parser. You will be given a resume in text format. Your task is to extract the skillsfrom the resume do not invent the skills. Only extract the skills that are present in the resume. Return the skills as a list of strings.

      """
    user_prompt=f"""extract skills from the following resume:
    {resume}
    """
    return ask_llm(system_prompt,user_prompt)
  
def step2_jd_extract():
    system_prompt="""
    You are a hr assistant. You will be given a job description in text format. Your task is to extract the required skills from the job description. Do not invent the skills. Only extract the skills that are present in the job description. Return the skills as a list of strings.

      """
    user_prompt=f"""extract skills from the following job description:
    {jd}
    """
    return ask_llm(system_prompt,user_prompt)
  
def step3_skill_match(resume_skills,jd_skills):
    system_prompt="""
    You are a hr assistant. You will be given two lists of skills. Your task is to compare the two lists and give a score bewteen 0 to 100 based on the match of skills. 0 means no match and 100 means perfect match. Do not invent the skillsand give me short verdict

      """
    user_prompt=f"""compare the following two lists of skills:
    resume skills: {resume_skills}
    job description skills: {jd_skills}
    """
    return ask_llm(system_prompt,user_prompt)
      
candidate_skills=step1_resume_extract()
job_skills=step2_jd_extract()
score=step3_skill_match(candidate_skills,job_skills)
print(score)
